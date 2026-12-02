import argparse, json
from pathlib import Path
import torch
from kobra.model import KobraGPT
from kobra.tokenizer import KobraBPETokenizer, BOS, EOS

def main():
    p = argparse.ArgumentParser(description="Czat z lokalnym modelem KOBRA AI")
    p.add_argument("--checkpoint", default="checkpoints/kobra_final.pt")
    p.add_argument("--tokenizer", default="tokenizer.json")
    p.add_argument("--max-new-tokens", type=int, default=180)
    args = p.parse_args()
    ckpt = torch.load(args.checkpoint, map_location="cpu")
    cfg = ckpt["config"]
    tok = KobraBPETokenizer.load(args.tokenizer)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = KobraGPT(
        vocab_size=cfg["vocab_size"], context_length=cfg["context_length"],
        d_model=cfg["d_model"], n_layers=cfg["n_layers"], n_heads=cfg["n_heads"],
        d_ff=cfg["d_ff"], dropout=cfg["dropout"]
    ).to(device)
    model.load_state_dict(ckpt["model"])
    model.eval()
    active_vocab = ckpt.get("active_vocab_size", tok.active_vocab_size)
    print(f"KOBRA AI | urządzenie: {device} | wpisz /exit aby zakończyć")
    print("Uwaga: na tym etapie model przewiduje tokeny; nie jest jeszcze agentem narzędziowym.")
    while True:
        prompt = input("\nTy > ").strip()
        if prompt == "/exit": break
        if not prompt: continue
        ids = tok.encode(prompt, add_bos=True)
        x = torch.tensor([ids], dtype=torch.long, device=device)
        with torch.no_grad():
            y = model.generate(x, args.max_new_tokens, active_vocab_size=active_vocab)
        new_ids = y[0, len(ids):].tolist()
        print("\nKOBRA AI > " + tok.decode(new_ids))

if __name__ == "__main__":
    main()
