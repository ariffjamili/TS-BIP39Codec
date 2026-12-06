#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Ariff Jamili Miskon (Toozkar Systems)
"""Offline BIP39 word/prefix <-> 11-bit binary converter with checksum verification.

Run on an offline machine only. Never pass a real seed phrase as command-line
arguments: they are saved in shell history and visible to other processes.
Run with no arguments to get a hidden prompt.
"""

import argparse
import getpass
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

__version__ = "1.1.0"

DEFAULT_WORDLIST = Path(__file__).resolve().parent / "english.txt"

# SHA-256 of the official BIP39 English wordlist, normalised to one word per
# line with LF line endings. Matches bitcoin/bips bip-0039/english.txt and the
# Trezor `mnemonic` package copy.
OFFICIAL_WORDLIST_SHA256 = "2f5eed53a4727b4bf8880d8f3f199efc90e58503646d9ff8eff3a2ed3b24dbda"

# BIP39 valid lengths: words -> (entropy bits, checksum bits)
VALID_LENGTHS = {n: (n * 11 * 32 // 33, n * 11 // 33) for n in (12, 15, 18, 21, 24)}

EXIT_OK = 0
EXIT_BAD_CHECKSUM = 1
EXIT_INPUT_ERROR = 2
EXIT_NONSTANDARD_LENGTH = 3

# Official BIP39 test vectors (entropy hex, mnemonic) from trezor/python-mnemonic vectors.json.
SELF_TEST_VECTORS = [
    ("00000000000000000000000000000000",
     "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"),
    ("7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f",
     "legal winner thank year wave sausage worth useful legal winner thank yellow"),
    ("80808080808080808080808080808080",
     "letter advice cage absurd amount doctor acoustic avoid letter advice cage above"),
    ("ffffffffffffffffffffffffffffffff",
     "zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo wrong"),
    ("000000000000000000000000000000000000000000000000",
     "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon "
     "abandon abandon abandon abandon abandon agent"),
    ("0000000000000000000000000000000000000000000000000000000000000000",
     "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon "
     "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon art"),
    ("ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff",
     "zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo zoo vote"),
]


class Wordlist:
    def __init__(self, words: list[str]):
        self.words = words
        self.index = {w: i for i, w in enumerate(words)}
        self.prefix = {w[:4]: w for w in words}


def normalize(text: str) -> str:
    return unicodedata.normalize("NFKD", text).strip().lower()


def load_wordlist(path: Path, skip_hash_check: bool = False) -> Wordlist:
    if not path.is_file():
        raise FileNotFoundError(f"Wordlist not found: {path}")

    words = [normalize(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(words) != 2048 or len(set(words)) != 2048:
        raise ValueError(f"Invalid BIP39 wordlist: expected 2048 unique words, got {len(set(words))}")
    if len({w[:4] for w in words}) != 2048:
        raise ValueError("Invalid BIP39 wordlist: 4-letter prefixes are not unique")

    digest = hashlib.sha256(("\n".join(words) + "\n").encode("utf-8")).hexdigest()
    if digest != OFFICIAL_WORDLIST_SHA256 and not skip_hash_check:
        raise ValueError(
            "Wordlist does not match the official BIP39 English list "
            f"(sha256 {digest}). Use --skip-wordlist-hash only for a non-English list you trust."
        )
    return Wordlist(words)


def resolve_word(token: str, wl: Wordlist, position: int) -> tuple[str, int]:
    t = normalize(token)
    if t in wl.index:
        return t, wl.index[t]
    # Any token of 4+ letters is matched by its first 4 letters, then must be a
    # prefix of that word (so "aban", "aband", "abando" all work, typos don't).
    if len(t) >= 4 and t[:4] in wl.prefix and wl.prefix[t[:4]].startswith(t):
        word = wl.prefix[t[:4]]
        return word, wl.index[word]
    raise ValueError(f"Word #{position} is not a BIP39 word or unique 4-letter prefix")


def encode(wl: Wordlist, text: str) -> list[tuple[str, int, str]]:
    tokens = text.split()
    if not tokens:
        raise ValueError("No words or prefixes provided")
    rows = []
    for pos, tok in enumerate(tokens, 1):
        word, idx = resolve_word(tok, wl, pos)
        rows.append((word, idx, f"{idx:011b}"))
    return rows


def decode(wl: Wordlist, text: str) -> list[tuple[str, int, str]]:
    bits = re.sub(r"\s+", "", text)
    if not bits:
        raise ValueError("No binary input provided")
    if not re.fullmatch(r"[01]+", bits):
        raise ValueError("Binary input may contain only 0, 1 and whitespace")
    if len(bits) % 11:
        raise ValueError(f"Binary length must be a multiple of 11; got {len(bits)} (remainder {len(bits) % 11})")
    chunks = [bits[i:i + 11] for i in range(0, len(bits), 11)]
    return [(wl.words[int(c, 2)], int(c, 2), c) for c in chunks]


def check_checksum(bitstream: str) -> dict:
    n = len(bitstream) // 11
    if n not in VALID_LENGTHS:
        return {"status": "SKIPPED", "words": n,
                "reason": f"{n} words is not a BIP39 length (12, 15, 18, 21 or 24)"}
    ent_len, cs_len = VALID_LENGTHS[n]
    entropy = int(bitstream[:ent_len], 2).to_bytes(ent_len // 8, "big")
    expected = f"{hashlib.sha256(entropy).digest()[0]:08b}"[:cs_len]
    provided = bitstream[ent_len:]
    return {"status": "VALID" if provided == expected else "INVALID", "words": n,
            "entropy_bits": ent_len, "checksum_bits": cs_len,
            "provided": provided, "expected": expected, "entropy_hex": entropy.hex()}


def valid_last_words(wl: Wordlist, first_words: list[str]) -> list[str]:
    """All words that complete `first_words` into a phrase with a valid checksum."""
    head = "".join(f"{wl.index[w]:011b}" for w in first_words)
    n = len(first_words) + 1
    if n not in VALID_LENGTHS:
        raise ValueError(f"--last-word needs 11, 14, 17, 20 or 23 words; got {len(first_words)}")
    ent_len, cs_len = VALID_LENGTHS[n]
    free_bits = 11 - cs_len
    out = []
    for k in range(2 ** free_bits):
        entropy_bits = head + f"{k:0{free_bits}b}"
        cs = f"{hashlib.sha256(int(entropy_bits, 2).to_bytes(ent_len // 8, 'big')).digest()[0]:08b}"[:cs_len]
        out.append(wl.words[int(f"{k:0{free_bits}b}" + cs, 2)])
    return out


def self_test(wl: Wordlist) -> bool:
    ok = True
    for ent_hex, phrase in SELF_TEST_VECTORS:
        rows = encode(wl, phrase)
        result = check_checksum("".join(b for _, _, b in rows))
        passed = result["status"] == "VALID" and result["entropy_hex"] == ent_hex
        roundtrip = " ".join(w for w, _, _ in decode(wl, "".join(b for _, _, b in rows))) == phrase
        passed = passed and roundtrip
        ok &= passed
        print(f"{'PASS' if passed else 'FAIL'}  {len(rows)} words  {ent_hex[:8]}…")
    bad = "abandon " * 11 + "abandon"
    rejected = check_checksum("".join(b for _, _, b in encode(wl, bad)))["status"] == "INVALID"
    ok &= rejected
    print(f"{'PASS' if rejected else 'FAIL'}  bad checksum is rejected")
    return ok


def read_input(args: argparse.Namespace) -> str:
    if args.values:
        print("WARNING: input passed as arguments is saved in shell history. "
              "Run with no arguments for a hidden prompt.", file=sys.stderr)
        return " ".join(args.values)
    if not sys.stdin.isatty():
        return sys.stdin.read()
    label = "binary" if args.decode else "words or 4-letter prefixes"
    if args.show_input:
        return input(f"Enter {label}: ")
    return getpass.getpass(f"Enter {label} (input hidden): ")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Offline BIP39 word/prefix <-> 11-bit binary converter.")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--encode", action="store_true", help="words or prefixes -> 11-bit binary")
    mode.add_argument("--decode", action="store_true", help="11-bit binary -> words")
    mode.add_argument("--last-word", action="store_true",
                      help="list every valid final word for 11/14/17/20/23 given words")
    mode.add_argument("--self-test", action="store_true", help="run official BIP39 test vectors and exit")
    p.add_argument("--wordlist", type=Path, default=DEFAULT_WORDLIST,
                   help="BIP39 wordlist (default: english.txt next to this script)")
    p.add_argument("--skip-wordlist-hash", action="store_true",
                   help="allow a wordlist that is not the official English list")
    p.add_argument("--show-entropy", action="store_true", help="print entropy hex (this IS your seed)")
    p.add_argument("--show-input", action="store_true", help="echo typed input at the prompt")
    p.add_argument("--allow-partial", action="store_true",
                   help="exit 0 for non-BIP39 lengths instead of exit 3")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    p.add_argument("values", nargs="*", help="input (avoid for real seeds; use the prompt)")
    return p


def main() -> int:
    args = build_parser().parse_args()
    try:
        wl = load_wordlist(args.wordlist, args.skip_wordlist_hash)
        if args.self_test:
            return EXIT_OK if self_test(wl) else EXIT_BAD_CHECKSUM

        raw = read_input(args)

        if args.last_word:
            words = [w for w, _, _ in encode(wl, raw)]
            candidates = valid_last_words(wl, words)
            print(json.dumps(candidates) if args.json else
                  f"{len(candidates)} valid final words:\n" + " ".join(candidates))
            return EXIT_OK

        rows = encode(wl, raw) if args.encode else decode(wl, raw)
    except (ValueError, FileNotFoundError, UnicodeDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return EXIT_INPUT_ERROR

    bitstream = "".join(b for _, _, b in rows)
    result = check_checksum(bitstream)
    if not args.show_entropy:
        result.pop("entropy_hex", None)

    if args.json:
        print(json.dumps({"rows": [{"pos": i, "word": w, "index": idx, "bits": b}
                                   for i, (w, idx, b) in enumerate(rows, 1)],
                          "bitstream": bitstream, "checksum": result}, indent=2))
    else:
        print(f"{'#':>3}  {'Word':<10} {'Index':>5}  11-bit")
        print("-" * 34)
        for i, (w, idx, b) in enumerate(rows, 1):
            print(f"{i:>3}  {w:<10} {idx:>5}  {b[:4]} {b[4:8]} {b[8:]}")
        print(f"\nPhrase: {' '.join(w for w, _, _ in rows)}")
        if result["status"] == "SKIPPED":
            print(f"\nChecksum SKIPPED: {result['reason']}")
        else:
            print(f"\nChecksum {result['status']} ({result['words']} words, "
                  f"{result['entropy_bits']}-bit entropy + {result['checksum_bits']}-bit checksum)")
            print(f"  Provided: {result['provided']}  Expected: {result['expected']}")
            if "entropy_hex" in result:
                print(f"  Entropy hex: {result['entropy_hex']}")

    if result["status"] == "INVALID":
        return EXIT_BAD_CHECKSUM
    if result["status"] == "SKIPPED" and not args.allow_partial:
        return EXIT_NONSTANDARD_LENGTH
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
