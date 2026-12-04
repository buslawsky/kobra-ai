"""Uruchamia cały pipeline KOBRA AI: tokenizer, dane, trening i czat."""

from pathlib import Path
import subprocess
import sys


PROJECT_DIR = Path(__file__).resolve().parent
STEPS = (
    ("Trenowanie tokenizera", "train_tokenizer.py"),
    ("Przygotowanie danych", "prepare_data.py"),
    ("Trenowanie modelu", "train.py"),
    ("Uruchamianie czatu", "chat.py"),
)


def main() -> int:
    for label, script in STEPS:
        print(f"\n=== {label} ===", flush=True)
        result = subprocess.run(
            [sys.executable, str(PROJECT_DIR / script)],
            cwd=PROJECT_DIR,
            check=False,
        )
        if result.returncode != 0:
            print(
                f"Etap {script} zakończył się błędem "
                f"(kod {result.returncode}); zatrzymuję pipeline.",
                file=sys.stderr,
            )
            return result.returncode

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
