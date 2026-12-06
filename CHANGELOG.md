# Changelog

All notable changes to this project are recorded in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.0] - 2026-12-06

### Added

- `bip39_codec.html`: a single-file browser edition that works offline with no installation. It has encode, decode, checksum, last-word and self-test modes, an embedded wordlist checked against the official SHA-256 hash, hidden input by default and a Content-Security-Policy that blocks network requests.
- User guide section on the browser edition, and a README section on when `bip39_codec.html` must be updated to match `bip39_codec.py` or `english.txt`.

## [1.0.0] - 2026-12-06

### Added

- `--encode` mode: converts BIP39 words, or unique prefixes of 4 or more letters, to 11-bit binary.
- `--decode` mode: converts 11-bit binary, with optional whitespace, to BIP39 words.
- SHA-256 checksum verification for all BIP39 lengths: 12, 15, 18, 21 and 24 words.
- `--last-word` mode: lists every valid final word for 11, 14, 17, 20 or 23 given words.
- `--self-test` mode: runs official BIP39 test vectors, including a negative checksum test.
- Wordlist integrity check against the SHA-256 of the official BIP39 English list, with `--skip-wordlist-hash` to override.
- Hidden interactive prompt, with `--show-input` to echo input for practice.
- A warning when input is passed as command-line arguments.
- `--show-entropy` option. Entropy is hidden by default.
- `--allow-partial` option for non-standard word counts.
- `--json` option for machine-readable output.
- `--version` option.
- Distinct exit codes: 0 valid, 1 invalid checksum, 2 input error, 3 non-standard length.
- Unicode NFKD normalisation of input and wordlist, as the BIP39 specification requires.
- The default wordlist path is the script's own folder, not the current working directory.
- Official BIP39 English wordlist (`english.txt`).
- README, user guide and changelog.
- MIT License.

[Unreleased]: https://github.com/ariffjamili/TS-BIP39Codec/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/ariffjamili/TS-BIP39Codec/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/ariffjamili/TS-BIP39Codec/releases/tag/v1.0.0
