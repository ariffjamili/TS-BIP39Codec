# TS-BIP39 Codec

An offline command-line tool from Toozkar Systems. It converts BIP39 seed phrase words into 11-bit binary and back, and verifies the BIP39 checksum.

Use it to make or check a metal or paper backup of a seed phrase written as 0s and 1s.

It comes in two editions that give the same results:

- **Command line:** `bip39_codec.py`, for Python 3.9 or newer.
- **Browser:** `bip39_codec.html`, one self-contained file that runs in any modern browser with no installation. See [Browser edition](#browser-edition).

**[Download bip39_codec.html](https://github.com/ariffjamili/TS-BIP39Codec/releases/latest/download/bip39_codec.html)** (latest release, one file, about 37 KB)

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

## Browser edition

`bip39_codec.html` is a single file with the wordlist, the SHA-256 code and the interface built in. Nothing else is needed, so it suits phones, tablets and computers without Python.

1. While online, [download `bip39_codec.html` from the latest release](https://github.com/ariffjamili/TS-BIP39Codec/releases/latest/download/bip39_codec.html). Save it; you don't need any other file. Alternatively, download it from [all releases](https://github.com/ariffjamili/TS-BIP39Codec/releases).
2. Open it in a browser and run the **Self-test** tab. Every line should say `PASS`.
3. Switch the internet off, then reopen the file. The page shows a red banner if the device still looks online.
4. Use the **Words to binary**, **Binary to words** and **Find last word** tabs.
5. Press **Clear** and close the browser when you finish.

The browser edition has the same encode, decode, checksum, last-word and self-test logic as the command-line tool, and it checks its embedded wordlist against the official SHA-256 hash every time it loads. It also:

- hides typed input by default, with a **Show input** switch for practice
- hides the entropy unless you tick **Show entropy**
- stores nothing: no cookies, no local storage, and a Content-Security-Policy that blocks every network request
- clears its inputs and results when the tab is closed or left

### Keeping the HTML in step with the Python tool

The browser edition is a hand-written copy of the Python logic, not something generated from it. Nothing updates it automatically, so a change to `bip39_codec.py` or `english.txt` can leave the two editions giving different results.

**Update `bip39_codec.html` when any of these change:**

| Change in the Python edition | What to update in `bip39_codec.html` |
| --- | --- |
| The words in `english.txt` | `WORDLIST_TEXT`: the 2048 words in order, separated by single spaces |
| `OFFICIAL_WORDLIST_SHA256` | `OFFICIAL_WORDLIST_SHA256`, with the same value |
| `normalize()`: how input is cleaned, for example NFKD or lower case | `normalize()` |
| `resolve_word()`: how words and prefixes are matched | `resolveWord()` |
| `encode()` or `decode()`: how input is split, validated or rejected, including error messages | `encode()` and `decode()` |
| `VALID_LENGTHS` or `check_checksum()`: the supported lengths or the checksum rule | `VALID_LENGTHS` and `checkChecksum()` |
| `valid_last_words()` | `validLastWords()` |
| `SELF_TEST_VECTORS` or the checks in `self_test()` | `SELF_TEST_VECTORS` and the `test()` runner |
| `__version__` | The version in the page subtitle and the footer |

**No HTML change is needed** for changes that only affect the command line: options and `argparse` settings, the hidden prompt, reading standard input, `--json` output, exit codes, `--wordlist` and `--skip-wordlist-hash`, and the text layout of terminal output.

**After you update the HTML:**

1. Open `bip39_codec.html` and run the **Self-test** tab. Every line must say `PASS`.
2. Run `python3 bip39_codec.py --self-test` and check that it passes too.
3. Encode and decode a few public test phrases in both editions, including one with a bad checksum and one with a non-standard word count. Check that the words, 11-bit values, checksum result and expected checksum bits match.
4. Add an entry for the browser edition to the [changelog](CHANGELOG.md).

The page's own wordlist check does not catch a missed update. It compares the embedded words with the hash embedded in the same file, so an HTML file that still holds the old list keeps passing its self-test. The check only fails when someone edits the embedded words without updating the hash to match. Follow the table above every time.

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
- Neither Python nor a browser can reliably erase input from memory. Run the tool on an offline machine and shut it down afterwards.
- `--last-word` only recovers a missing final word, not a word in any other position.

## Project structure

```
TS-BIP39Codec/
├── bip39_codec.py      # the command-line tool
├── bip39_codec.html    # the browser edition, a single offline file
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
