
from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from tqdm import trange

from kobra.model import KobraGPT, count_parameters
from kobra.tokenizer import KobraBPETokenizer


class TokenStream(Dataset):
    def __init__(self, path, context):
        self.data = np.memmap(path, dtype=np.uint16, mode="r")
        self.context = context
        self.length = max(0, len(self.data) - context - 1)

    def __len__(self):
        return self.length

    def __getitem__(self, index):
        x = np.array(
            self.data[index:index+self.context],
            dtype=np.int64
        )
        y = np.array(
            self.data[index+1:index+self.context+1],
            dtype=np.int64
        )
        return torch.from_numpy(x), torch.from_numpy(y)


@torch.no_grad()
def evaluate(model, loader, device):
    model.eval()
    losses = []

    for x, y in loader:
        x, y = x.to(device), y.to(device)

        with torch.autocast(
            device_type="cuda",
            dtype=torch.float16,
            enabled=(device.type == "cuda")
        ):
            _, loss = model(x, y)

        losses.append(loss.item())

    model.train()
    return sum(losses) / max(1, len(losses))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--config", default="config.json")
    p.add_argument("--data", default="data/processed")
    p.add_argument("--tokenizer", default="tokenizer.json")
    p.add_argument("--out", default="checkpoints")
    p.add_argument("--resume", default="")
    args = p.parse_args()

    cfg = json.loads(
        Path(args.config).read_text(encoding="utf-8")
    )

    tok = KobraBPETokenizer.load(args.tokenizer)

    random.seed(cfg["seed"])
    np.random.seed(cfg["seed"])
    torch.manual_seed(cfg["seed"])

    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(cfg["seed"])
        torch.backends.cuda.matmul.allow_tf32 = True

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    print("Urządzenie:", device)

    if device.type == "cuda":
        print("GPU:", torch.cuda.get_device_name(0))

    train_ds = TokenStream(
        Path(args.data) / "train.bin",
        cfg["context_length"]
    )

    val_ds = TokenStream(
        Path(args.data) / "val.bin",
        cfg["context_length"]
    )

    if len(train_ds) < 1:
        raise SystemExit("Za mało tokenów treningowych.")

    if len(val_ds) < 1:
        raise SystemExit("Za mało tokenów walidacyjnych.")

    train_loader = DataLoader(
        train_ds,
        batch_size=cfg["batch_size"],
        shuffle=True,
        num_workers=0,
        drop_last=True
    )

    val_loader = DataLoader(
        val_ds,
        batch_size=cfg["batch_size"],
        shuffle=False,
        num_workers=0,
        drop_last=False
    )

    model = KobraGPT(
        vocab_size=cfg["vocab_size"],
        context_length=cfg["context_length"],
        d_model=cfg["d_model"],
        n_layers=cfg["n_layers"],
        n_heads=cfg["n_heads"],
        d_ff=cfg["d_ff"],
        dropout=cfg["dropout"]
    ).to(device)

    print(f"Parametry: {count_parameters(model):,}")

    # Niższy learning rate
    base_lr = min(cfg["learning_rate"], 1e-4)

    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=base_lr,
        weight_decay=cfg["weight_decay"]
    )

    scaler = torch.amp.GradScaler(
        "cuda",
        enabled=(device.type == "cuda")
    )

    start_step = 0
    best_val_loss = float("inf")
    patience = 5
    patience_counter = 0

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    if args.resume:
        checkpoint = torch.load(
            args.resume,
            map_location=device,
            weights_only=False
        )

        model.load_state_dict(checkpoint["model"])
        optimizer.load_state_dict(checkpoint["optimizer"])

        start_step = checkpoint.get("step", 0)
        best_val_loss = checkpoint.get(
            "best_val_loss", float("inf")
        )
        patience_counter = checkpoint.get(
            "patience_counter", 0
        )

        print("Wznowiono od kroku:", start_step)
        print("Najlepszy val_loss:", best_val_loss)

    model.train()
    loader_iter = iter(train_loader)

    bar = trange(
        start_step,
        cfg["max_steps"],
        desc="Trening KOBRA AI"
    )

    for step in bar:

        # Warmup + cosine decay
        if step < cfg["warmup_steps"]:
            lr = base_lr * (step + 1) / max(
                1, cfg["warmup_steps"]
            )
        else:
            progress = (
                step - cfg["warmup_steps"]
            ) / max(
                1,
                cfg["max_steps"] - cfg["warmup_steps"]
            )

            lr = base_lr * 0.5 * (
                1 + math.cos(math.pi * min(progress, 1))
            )

        for group in optimizer.param_groups:
            group["lr"] = lr

        optimizer.zero_grad(set_to_none=True)

        total_loss = 0.0

        for _ in range(cfg["grad_accum_steps"]):
            try:
                x, y = next(loader_iter)
            except StopIteration:
                loader_iter = iter(train_loader)
                x, y = next(loader_iter)

            x, y = x.to(device), y.to(device)

            with torch.autocast(
                device_type="cuda",
                dtype=torch.float16,
                enabled=(device.type == "cuda")
            ):
                _, loss = model(x, y)
                loss = loss / cfg["grad_accum_steps"]

            scaler.scale(loss).backward()
            total_loss += loss.item()

        scaler.unscale_(optimizer)

        torch.nn.utils.clip_grad_norm_(
            model.parameters(), 1.0
        )

        scaler.step(optimizer)
        scaler.update()

        bar.set_postfix(
            loss=f"{total_loss:.3f}",
            lr=f"{lr:.2e}"
        )

        # Ewaluacja
        if (step + 1) % cfg["eval_interval"] == 0:

            val_loss = evaluate(
                model, val_loader, device
            )

            print(
                f"\nKrok {step+1}: "
                f"val_loss={val_loss:.4f}"
            )

            if val_loss < best_val_loss:

                best_val_loss = val_loss
                patience_counter = 0

                torch.save({
                    "step": step + 1,
                    "model": model.state_dict(),
                    "optimizer": optimizer.state_dict(),
                    "config": cfg,
                    "active_vocab_size": tok.active_vocab_size,
                    "best_val_loss": best_val_loss,
                    "patience_counter": patience_counter
                }, out / "kobra_best.pt")

                print(
                    "NOWY NAJLEPSZY MODEL!",
                    f"val_loss={best_val_loss:.4f}"
                )

            else:
                patience_counter += 1

                print(
                    f"Brak poprawy: "
                    f"{patience_counter}/{patience}"
                )

            # Early stopping
            if patience_counter >= patience:
                print("\nEARLY STOPPING!")
                print("Najlepszy val_loss:", best_val_loss)
                break

        # Zwykłe checkpointy
        if (step + 1) % cfg["save_interval"] == 0:
            path = out / f"kobra_step_{step+1}.pt"

            torch.save({
                "step": step + 1,
                "model": model.state_dict(),
                "optimizer": optimizer.state_dict(),
                "config": cfg,
                "active_vocab_size": tok.active_vocab_size,
                "best_val_loss": best_val_loss,
                "patience_counter": patience_counter
            }, path)

            print("\nCheckpoint:", path)

    print("\nTrening zakończony.")
    print("Najlepszy val_loss:", best_val_loss)
    print("Najlepszy model:", out / "kobra_best.pt")


if __name__ == "__main__":
    main()
