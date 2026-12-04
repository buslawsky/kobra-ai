import argparse
from pathlib import Path
from kobra.data import collect_texts
from kobra.tokenizer import KobraBPETokenizer

def main():
    p = argparse.ArgumentParser(description="Trenuj własny byte-level BPE dla KOBRA AI")
    p.add_argument("--data", default="data/raw")
    p.add_argument("--out", default="tokenizer.json")
    p.add_argument("--vocab-size", type=int, default=16384)
    p.add_argument("--max-merges", type=int, default=2048,
                   help="Liczba wyuczonych merge'y; reszta słownika pozostaje zarezerwowana.")
    p.add_argument("--max-bytes", type=int, default=100000)
    args = p.parse_args()
    texts = collect_texts(args.data)
    if not texts:
        raise SystemExit("Brak danych. Dodaj pliki kodu do data/raw.")
    print(f"Pliki do próbkowania: {len(texts)}")
    tokenizer = KobraBPETokenizer.train(
        texts, vocab_size=args.vocab_size,
        max_merges=args.max_merges, max_train_bytes=args.max_bytes
    )
    tokenizer.save(args.out)
    print(f"Zapisano {args.out}; aktywny słownik: {tokenizer.active_vocab_size}, "
          f"rozmiar modelu: {tokenizer.vocab_size}")

if __name__ == "__main__":
    main()
