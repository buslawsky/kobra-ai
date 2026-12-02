from __future__ import annotations
from pathlib import Path
import random
import numpy as np
from .tokenizer import KobraBPETokenizer

EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".c", ".h", ".cpp", ".hpp",
    ".cs", ".go", ".rs", ".php", ".rb", ".swift", ".kt", ".kts", ".scala",
    ".html", ".css", ".scss", ".json", ".yaml", ".yml", ".toml", ".xml",
    ".sql", ".sh", ".bat", ".ps1", ".lua", ".r", ".m", ".mm", ".dart",
    ".vue", ".svelte", ".md", ".txt"
}
IGNORED_DIRS = {
    ".git", ".venv", "venv", "node_modules", "__pycache__", "dist", "build",
    ".idea", ".vscode", "target", "vendor"
}

def collect_texts(root: str, max_files=10000, max_file_bytes=1_000_000):
    root_path = Path(root)
    texts = []
    count = 0
    for path in root_path.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
            continue
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        try:
            if path.stat().st_size > max_file_bytes:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            if text.strip():
                texts.append(text)
                count += 1
                if count >= max_files:
                    break
        except OSError:
            pass
    return texts

def make_dataset(raw_dir, tokenizer_path, output_dir, val_fraction=0.05):
    texts = collect_texts(raw_dir)
    if not texts:
        raise SystemExit(f"Nie znaleziono plików tekstowych/kodu w {raw_dir}")
    tokenizer = KobraBPETokenizer.load(tokenizer_path)
    random.Random(42).shuffle(texts)
    split = max(1, int(len(texts) * val_fraction)) if len(texts) > 1 else 0
    val_texts = texts[:split]
    train_texts = texts[split:] if split else texts
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    def encode_all(items, name):
        ids = [tokenizer.encode(t) + [258] for t in items]
        flat = np.array([token for seq in ids for token in seq], dtype=np.uint16)
        flat.tofile(out / f"{name}.bin")
        print(f"{name}: {len(items)} plików, {len(flat):,} tokenów")
    encode_all(train_texts, "train")
    if val_texts:
        encode_all(val_texts, "val")
    else:
        # Keep evaluation available for tiny one-file experiments.
        encode_all(train_texts, "val")
