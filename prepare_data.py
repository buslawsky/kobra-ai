import argparse
from kobra.data import make_dataset

def main():
    p = argparse.ArgumentParser(description="Tokenizuj dane treningowe KOBRA AI")
    p.add_argument("--data", default="data/raw")
    p.add_argument("--tokenizer", default="tokenizer.json")
    p.add_argument("--out", default="data/processed")
    args = p.parse_args()
    make_dataset(args.data, args.tokenizer, args.out)

if __name__ == "__main__":
    main()
