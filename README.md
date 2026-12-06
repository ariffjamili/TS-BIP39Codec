# TS-BIP39 Codec

An offline command-line tool from Toozkar Systems. It converts BIP39 seed phrase words into 11-bit binary and back, and verifies the BIP39 checksum.

Use it to make or check a metal or paper backup of a seed phrase written as 0s and 1s.

> **Security warning**
> A seed phrase is the full key to a crypto wallet. Run this tool only on a computer with the internet switched off. Never pass real words as command-line arguments, because your shell saves them in its history. Run the tool with no arguments to get a hidden prompt.

## Features

- **Encode:** words, or their unique 4-letter prefixes, to 11-bit binary.
- **Decode:** 11-bit binary back to words.
- **Checksum check:** SHA-256 checksum verification for every BIP39 length: 12, 15, 18, 21 and 24 words.
- **Last-word finder:** lists every valid final word for a phrase that is missing only its last word.
- **Wordlist check:** compares `english.txt` with the SHA-256 hash of the official BIP39 English wordlist on every run.
- **Self-test:** runs the official BIP39 test vectors.
- **Hidden input:** the interactive prompt hides your typing, and entropy is hidden unless you ask for it.
- **For scripts:** JSON output and distinct exit codes.
- **No dependencies:** Python standard library only. It never makes a network connection.

## Requirements

- Python 3.9 or newer
- `english.txt`, the official BIP39 English wordlist, which is included in this repository

## Installation

Do this while you are online, then switch the internet off before you use real words.

```bash
git clone https://github.com/ariffjamili/TS-BIP39Codec.git
cd TS-BIP39Codec
python3 bip39_codec.py --self-test
```

The self-test should print 8 lines that all start with `PASS`. On Windows, use `py` instead of `python3`.

### Verify the wordlist

The tool checks the wordlist itself, but you can also check it by hand:

```bash
shasum -a 256 english.txt      # macOS
sha256sum english.txt          # Linux
certutil -hashfile english.txt SHA256   # Windows
```

The expected hash is:

```
2f5eed53a4727b4bf8880d8f3f199efc90e58503646d9ff8eff3a2ed3b24dbda
```

This hash matches [`bip-0039/english.txt`](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt) in the bitcoin/bips repository. The tool normalises line endings before hashing, so a copy saved with Windows line endings still passes.

## Usage

| Task | Command |
| --- | --- |
| Run the self-test | `python3 bip39_codec.py --self-test` |
| Words to binary | `python3 bip39_codec.py --encode` |
| Binary to words | `python3 bip39_codec.py --decode` |
| Find a missing last word | `python3 bip39_codec.py --last-word` |
| Show the version | `python3 bip39_codec.py --version` |

Each mode asks for its input at a hidden prompt. Input can also come from standard input, for example through a pipe in a test script.

### Example

The public test phrase below holds no funds:

```
$ python3 bip39_codec.py --encode --show-input
Enter words or 4-letter prefixes: abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about
  #  Word       Index  11-bit
----------------------------------
  1  abandon        0  0000 0000 000
  ...
 12  about          3  0000 0000 011

Phrase: abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about

Checksum VALID (12 words, 128-bit entropy + 4-bit checksum)
  Provided: 0011  Expected: 0011
```

### Options

| Option | Effect |
| --- | --- |
| `--wordlist PATH` | Use a wordlist at `PATH`. The default is `english.txt` in the script's folder. |
| `--skip-wordlist-hash` | Accept a wordlist that does not match the official English hash |
| `--show-input` | Echo typed input at the prompt. Use for practice only. |
| `--show-entropy` | Print the entropy as hex. The entropy is the seed in another form. |
| `--allow-partial` | Exit with 0 for non-standard word counts instead of 3 |
| `--json` | Print machine-readable JSON |

### Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Checksum valid, or the self-test passed |
| 1 | Checksum invalid, or the self-test failed |
| 2 | Input error, for example an unknown word, bad binary or a missing or modified wordlist |
| 3 | Word count is not a BIP39 length (12, 15, 18, 21 or 24) |

## How it works

Each BIP39 word is a position in a 2048-word list, so it fits in 11 bits. A phrase is entropy followed by a checksum. The checksum is the first `entropy bits ÷ 32` bits of the SHA-256 hash of the entropy.

| Words | Total bits | Entropy bits | Checksum bits |
| --- | --- | --- | --- |
| 12 | 132 | 128 | 4 |
| 15 | 165 | 160 | 5 |
| 18 | 198 | 192 | 6 |
| 21 | 231 | 224 | 7 |
| 24 | 264 | 256 | 8 |

The tool splits the bitstream at the entropy length, hashes the entropy, and compares the expected checksum bits with the ones you provided. See the [BIP39 specification](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) for the full standard.

## Limitations

- English wordlist only, unless you supply another list with `--skip-wordlist-hash`.
- It does not derive keys or addresses, and it does not handle the optional BIP39 passphrase.
- Python cannot reliably erase input from memory. Run the tool on an offline machine and shut it down afterwards.
- `--last-word` only recovers a missing final word, not a word in any other position.

## Project structure

```
TS-BIP39Codec/
├── bip39_codec.py      # the tool
├── english.txt         # official BIP39 English wordlist
├── docs/
│   └── USER_GUIDE.md   # step-by-step guide for beginners
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Documentation

- [User guide](docs/USER_GUIDE.md): a step-by-step walkthrough for people new to seed phrases.
- [Changelog](CHANGELOG.md): release history.

## Versioning

This project follows [Semantic Versioning](https://semver.org/). Releases are listed in the [changelog](CHANGELOG.md).

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Ariff Jamili Miskon (Toozkar Systems).

`english.txt` is the official BIP39 English wordlist from [bitcoin/bips](https://github.com/bitcoin/bips/tree/master/bip-0039). BIP39 is also published under the MIT License.

The software is provided "as is", without warranty of any kind. You are responsible for keeping your seed phrase safe.
