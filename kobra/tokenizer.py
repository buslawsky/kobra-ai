"""Byte-level BPE tokenizer implemented for KOBRA AI (no external tokenizer library)."""
from __future__ import annotations
import json
from pathlib import Path

PAD = 256
BOS = 257
EOS = 258
FIRST_MERGE_ID = 259

class KobraBPETokenizer:
    def __init__(self, merges: list[tuple[int, int]], vocab_size: int = 8192):
        self.merges = [tuple(map(int, pair)) for pair in merges]
        self.vocab_size = int(vocab_size)
        self.active_vocab_size = FIRST_MERGE_ID + len(self.merges)
        self.ranks = {pair: rank for rank, pair in enumerate(self.merges)}

    @classmethod
    def train(cls, texts: list[str], vocab_size: int = 8192,
              max_merges: int = 1024, max_train_bytes: int = 100_000):
        # UTF-8 bytes make the tokenizer language-agnostic, including Unicode.
        corpus = []
        used = 0
        for text in texts:
            raw = text.encode("utf-8", errors="replace")
            remaining = max_train_bytes - used
            if remaining <= 0:
                break
            raw = raw[:remaining]
            used += len(raw)
            if raw:
                corpus.append(list(raw))
        merges = []
        limit = min(max_merges, vocab_size - FIRST_MERGE_ID)
        for step in range(limit):
            from collections import Counter
            counts = Counter()
            for seq in corpus:
                if len(seq) > 1:
                    counts.update(zip(seq, seq[1:]))
            if not counts:
                break
            pair, frequency = counts.most_common(1)[0]
            if frequency < 2:
                break
            new_id = FIRST_MERGE_ID + len(merges)
            merges.append(pair)
            a, b = pair
            for i, seq in enumerate(corpus):
                if len(seq) < 2:
                    continue
                out = []
                j = 0
                while j < len(seq):
                    if j + 1 < len(seq) and seq[j] == a and seq[j + 1] == b:
                        out.append(new_id)
                        j += 2
                    else:
                        out.append(seq[j])
                        j += 1
                corpus[i] = out
            if (step + 1) % 100 == 0:
                print(f"BPE: {step + 1}/{limit} merge, częstość pary={frequency}")
        return cls(merges, vocab_size=vocab_size)

    def encode(self, text: str, add_bos: bool = False, add_eos: bool = False) -> list[int]:
        ids = list(text.encode("utf-8", errors="replace"))
        # Apply merges in training order; each merge is applied left-to-right.
        for rank, (a, b) in enumerate(self.merges):
            new_id = FIRST_MERGE_ID + rank
            out = []
            i = 0
            changed = False
            while i < len(ids):
                if i + 1 < len(ids) and ids[i] == a and ids[i + 1] == b:
                    out.append(new_id)
                    i += 2
                    changed = True
                else:
                    out.append(ids[i])
                    i += 1
            if changed:
                ids = out
        if add_bos:
            ids.insert(0, BOS)
        if add_eos:
            ids.append(EOS)
        return ids

    def decode(self, ids: list[int]) -> str:
        pieces = {i: bytes([i]) for i in range(256)}
        for rank, (a, b) in enumerate(self.merges):
            pieces[FIRST_MERGE_ID + rank] = pieces[a] + pieces[b]
        data = bytearray()
        for token_id in ids:
            token_id = int(token_id)
            if token_id in (PAD, BOS, EOS):
                continue
            piece = pieces.get(token_id)
            if piece is not None:
                data.extend(piece)
        return data.decode("utf-8", errors="replace")

    def save(self, path: str | Path):
        payload = {
            "format": "kobra-byte-bpe-v1",
            "vocab_size": self.vocab_size,
            "merges": self.merges
        }
        Path(path).write_text(json.dumps(payload), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path):
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        if payload.get("format") != "kobra-byte-bpe-v1":
            raise ValueError("Nieobsługiwany format tokenizera.")
        return cls(payload["merges"], payload["vocab_size"])
