# TS-BIP39 Codec: User Guide

A step-by-step guide for people who have never worked with a seed phrase before.

## Contents

1. [What a seed phrase is](#what-a-seed-phrase-is)
2. [Safety rules](#safety-rules)
3. [What you need](#what-you-need)
4. [Step 1: Check or install Python](#step-1-check-or-install-python)
5. [Step 2: Get the files](#step-2-get-the-files)
6. [Step 3: Switch off the internet and run the self-test](#step-3-switch-off-the-internet-and-run-the-self-test)
7. [Step 4: Practise with the test phrase](#step-4-practise-with-the-test-phrase)
8. [Step 5: Convert your real words to 0s and 1s](#step-5-convert-your-real-words-to-0s-and-1s)
9. [Step 6: Read your backup back into words](#step-6-read-your-backup-back-into-words)
10. [Extra: Find a missing last word](#extra-find-a-missing-last-word)
11. [Step 7: Clean up](#step-7-clean-up)
12. [The browser edition: no Python needed](#the-browser-edition-no-python-needed)
13. [Troubleshooting](#troubleshooting)
14. [Glossary](#glossary)

## What a seed phrase is

A seed phrase is a list of 12 or 24 ordinary English words that acts as the master key to a crypto wallet. Anyone who has the words owns the money in that wallet. If you lose the words and the device, the money is gone for good.

The words come from a fixed list of exactly 2048 words, called the BIP39 wordlist. Every wallet that follows the BIP39 standard uses the same list.

Because there are 2048 words, each word can be written as a number from 0 to 2047. That number fits in 11 binary digits (bits). For example, "abandon" is word 0 (`00000000000`) and "about" is word 3 (`00000000011`).

**What the tool does:**

- **Encode:** turns your words into 0s and 1s, for example to punch onto a metal backup plate.
- **Decode:** turns 0s and 1s back into words, so you can check a backup.
- **Check:** the last word of every valid phrase carries a small check value (the checksum). If you copied one word wrong, the check almost always fails and the tool tells you.

The tool never connects to the internet and never touches your wallet.

**Two editions, same results:**

- **Command line** (`bip39_codec.py`): runs in a terminal and needs Python. Steps 1 to 7 cover this edition.
- **Browser** (`bip39_codec.html`): one file you open in a web browser. No Python, no installation, and it works on a phone or tablet too. See [The browser edition](#the-browser-edition-no-python-needed).

Pick whichever you find easier. If you are not comfortable with a terminal, use the browser edition.

## Safety rules

Breaking any one of these rules can cost you everything in the wallet.

1. **Never type your real words into anything online.** That includes websites, chat apps, AI assistants, email, notes apps and cloud documents.
2. **Never photograph or screenshot the words or the 0s and 1s.** Phone photos sync to the cloud automatically.
3. **Use the tool only with the internet switched off.**
4. **Practise with the test phrase first.**
5. **Never pass real words on the command line.** Always use the hidden prompt.
6. **Nobody legitimate will ever ask for your seed phrase.** Anyone who asks is trying to steal it.
7. **The binary version is just as secret as the words.** Protect it the same way.

## What you need

| Item | Details |
| --- | --- |
| A computer | Mac, Windows or Ubuntu Linux. A spare computer you can keep offline is best. For the browser edition, a phone or tablet also works. |
| Python 3.9 or newer | Command-line edition only. Step 1 shows how to check or install it. |
| This project's files | Command line: `bip39_codec.py` and `english.txt`, in the same folder. Browser: only `bip39_codec.html`. |
| Pen and paper, or a metal backup plate | To record the result |

Download everything while you are online. You switch the internet off before you use your real words.

## Step 1: Check or install Python

First open the **terminal**, a window where you type commands:

| Computer | How to open the terminal |
| --- | --- |
| Mac | Press Cmd + Space, type `Terminal`, press Enter |
| Windows | Press the Windows key, type `cmd`, press Enter |
| Ubuntu | Press Ctrl + Alt + T |

Then type the check command and press Enter:

| Computer | Check command | Use this word in later commands |
| --- | --- | --- |
| Mac | `python3 --version` | `python3` |
| Windows | `py --version` | `py` |
| Ubuntu | `python3 --version` | `python3` |

If you see something like `Python 3.12.4`, you are ready. Any version from 3.9 upwards works.

**If Python is missing:**

- **Mac:** a window may offer to install "command line developer tools". Click Install. Or use the installer from [python.org](https://www.python.org/downloads/).
- **Windows:** use the installer from [python.org](https://www.python.org/downloads/). On the first screen, tick **Add python.exe to PATH**. Reopen the terminal afterwards.
- **Ubuntu:** run `sudo apt install python3`.

This guide writes `python3`. On Windows, type `py` instead.

## Step 2: Get the files

1. On the [project page](https://github.com/ariffjamili/TS-BIP39Codec), click **Code**, then **Download ZIP**.
2. Unzip it to your Desktop and rename the folder to `bip39`.
3. In the terminal, move into the folder. Type `cd`, a space, then drag the folder into the terminal window and press Enter. Or type it out:

| Computer | Command |
| --- | --- |
| Mac or Ubuntu | `cd ~/Desktop/bip39` |
| Windows | `cd %USERPROFILE%\Desktop\bip39` |

The tool checks `english.txt` against the official list every time it runs, and refuses to work if the file has been changed.

## Step 3: Switch off the internet and run the self-test

1. Turn off Wi-Fi and unplug any network cable. The computer stays offline from here on.
2. Run:

    ```
    python3 bip39_codec.py --self-test
    ```

3. You should see 8 lines, all starting with **PASS**:

    ```
    PASS  12 words  00000000…
    PASS  12 words  7f7f7f7f…
    PASS  12 words  80808080…
    PASS  12 words  ffffffff…
    PASS  18 words  00000000…
    PASS  24 words  00000000…
    PASS  24 words  ffffffff…
    PASS  bad checksum is rejected
    ```

If any line says **FAIL**, or you see an error, stop. Don't use the tool with real words. See [Troubleshooting](#troubleshooting).

## Step 4: Practise with the test phrase

This public test phrase holds no money, so it is safe to type and see on screen:

```
abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about
```

1. Run the command below. `--show-input` makes your typing visible, which is fine for practice only.

    ```
    python3 bip39_codec.py --encode --show-input
    ```

2. Type the test phrase and press Enter.
3. You should see:

    ```
      #  Word       Index  11-bit
    ----------------------------------
      1  abandon        0  0000 0000 000
      …
     11  abandon        0  0000 0000 000
     12  about          3  0000 0000 011

    Phrase: abandon abandon … abandon about

    Checksum VALID (12 words, 128-bit entropy + 4-bit checksum)
      Provided: 0011  Expected: 0011
    ```

4. Try a deliberate mistake: run the same command and type `abandon` twelve times. The result now says **Checksum INVALID**. That is what a copying mistake looks like.

## Step 5: Convert your real words to 0s and 1s

Check first: the internet is off, nobody can see your screen, and no camera is pointing at it.

1. Run this, **without** `--show-input`:

    ```
    python3 bip39_codec.py --encode
    ```

2. At the prompt `Enter words or 4-letter prefixes (input hidden):`, type your words in order, with a space between each, and press Enter.
    - Nothing appears as you type. That is normal.
    - You may type just the first 4 letters of each word, e.g. `aban` for abandon. Three-letter words are typed in full.
    - Type the words. Don't copy and paste them.
3. Read the result:
    - **Checksum VALID**: every word is a real BIP39 word and the phrase is consistent.
    - **Checksum INVALID**: at least one word is wrong, or two are swapped. Check your original backup.
    - **Error: Word #N is not a BIP39 word**: word number N is misspelled.
4. Copy the **11-bit** column onto your backup, one row per word, in order. The spaces in `0000 0000 011` are only there to make copying easier.
5. This tool counts from 0, so abandon is 0. Some metal plates count words from 1. If yours does, follow the plate's own instructions rather than copying the 11-bit column.

## Step 6: Read your backup back into words

Do this straight after making a backup, to prove it was copied correctly. It is also how you recover the words later.

1. Run:

    ```
    python3 bip39_codec.py --decode
    ```

2. At the hidden prompt, type the 0s and 1s **from your backup**, not from the screen. Spaces and line breaks are fine.
3. Check the result:
    - **Checksum VALID**, and the words under **Phrase:** match your original list exactly: the backup is good.
    - **Checksum INVALID**: a 0 or 1 is wrong somewhere. Compare each row of 11 digits.
    - **Error: Binary length must be a multiple of 11**: a digit is missing or extra. A 12-word phrase is 132 digits, and 24 words is 264.

## Extra: Find a missing last word

If your backup is missing only the **last** word, the tool can list every word that could fit.

1. Run:

    ```
    python3 bip39_codec.py --last-word
    ```

2. Type every word except the last one: 11 words for a 12-word phrase, or 23 for 24 words.
3. The tool lists the possible last words:

| Phrase length | Possible last words |
| --- | --- |
| 12 words | 128 |
| 24 words | 8 |

Only one of them is yours. To find which, restore the wallet in your wallet app with each candidate until the expected balance appears. Never do this on a website.

## Step 7: Clean up

1. Clear the terminal screen:

| Computer | Clear the screen |
| --- | --- |
| Mac | Press Cmd + K |
| Windows | Type `cls`, press Enter |
| Ubuntu | Type `reset`, press Enter |

2. Close the terminal window.
3. Shut the computer down fully. Don't just put it to sleep.
4. Destroy any rough paper notes.
5. Store the finished backup somewhere safe and private.

As long as you used the hidden prompt, your words were not saved in the computer's command history.

## The browser edition: no Python needed

`bip39_codec.html` does everything Steps 3 to 6 do, inside a web browser. The wordlist is built into the file, so you need nothing else. Every safety rule above still applies.

### Get the file

1. While online, open this link: [download `bip39_codec.html`](https://github.com/ariffjamili/TS-BIP39Codec/releases/latest/download/bip39_codec.html). It always gives you the newest version, and the download starts straight away.
2. If your browser asks what to do with the file, choose **Save** or **Download**.
3. Keep the file somewhere easy to find, such as your Desktop or a USB stick. On a phone, save it to the Files app.

Download it only from this link or the [project's releases page](https://github.com/ariffjamili/TS-BIP39Codec/releases). A copy someone sends you could have been changed to steal your words.

### Run the self-test

1. Double-click the file. It opens in your web browser. On a phone, open it from the Files app.
2. Click the **Self-test** tab, then **Run self-test**.
3. You should see 9 lines, all saying **PASS**, and then "All checks passed." The first line checks that the built-in wordlist is the official one.

If any line says **FAIL**, or a red "Wordlist check failed" banner appears, don't use the file. Download a fresh copy.

### Switch off the internet

1. Turn off Wi-Fi and mobile data, and unplug any network cable. On a phone, turning on airplane mode does this.
2. Close the browser tab and open the file again.
3. If a red banner says **This device looks online**, the internet is still on. Switch it off before going further.

### Practise, then convert your real words

The tabs match the command-line steps:

| Tab | Same as |
| --- | --- |
| **Words to binary** | [Step 5](#step-5-convert-your-real-words-to-0s-and-1s): words to 0s and 1s |
| **Binary to words** | [Step 6](#step-6-read-your-backup-back-into-words): check your backup |
| **Find last word** | [Find a missing last word](#extra-find-a-missing-last-word) |

1. Practise first. Open **Words to binary**, tick **Show input**, type the test phrase from [Step 4](#step-4-practise-with-the-test-phrase) and click **Convert**. The result should end with **Checksum VALID**.
2. For your real words, untick **Show input**. Your typing then shows as dots. Type your words and click **Convert**. On a computer, Ctrl + Enter (Cmd + Enter on a Mac) also converts.
3. Read the result the same way as in Step 5: **Checksum VALID** means the phrase is consistent, **Checksum INVALID** means a word is wrong or two are swapped.
4. Copy the **11-bit** column onto your backup by hand.
5. Check the backup on the **Binary to words** tab, typing the 0s and 1s from your backup, not from the screen.

Leave **Show entropy** unticked. The entropy is your seed in another form.

### Clean up

1. Click **Clear** on each tab you used.
2. Close the browser completely, not just the tab.
3. Shut the device down, or restart the phone, before you switch the internet back on.

The page saves nothing: no history of your input, no cookies and no stored data. It also clears itself when you close or leave the tab.

## Troubleshooting

| What you see | What it means | What to do |
| --- | --- | --- |
| `command not found` or `'python3' is not recognized` | Python isn't installed, or Windows needs `py` | Use `py` on Windows. Otherwise redo Step 1. |
| `can't open file ... bip39_codec.py` | The terminal isn't in the project folder | Redo the `cd` command in Step 2. |
| `Error: Wordlist not found` | `english.txt` is missing or misnamed | Put `english.txt` in the same folder as `bip39_codec.py`. |
| `Error: Wordlist does not match the official BIP39 English list` | The word file is wrong or changed | Download the project again. |
| `Error: Word #N is not a BIP39 word...` | Word number N is misspelled | Check that word against your backup. |
| `Checksum INVALID` | One word is wrong, or two are swapped | Recheck each word and its order. |
| `Error: Binary length must be a multiple of 11` | A 0 or 1 is missing or extra | Count 11 digits per word. |
| `Checksum SKIPPED` | The word count isn't 12, 15, 18, 21 or 24 | Check you typed every word, once each. |
| Nothing appears as I type | The prompt hides input on purpose | Keep typing and press Enter. |
| A self-test line says `FAIL` | The tool or word file is damaged | Download the project again. Don't use the tool until every line says PASS. |
| Browser: red **Wordlist check failed** banner | The HTML file has been changed or damaged | Delete it and download a fresh copy from the project page. |
| Browser: red **This device looks online** banner | Wi-Fi, mobile data or a cable is still connected | Switch the internet off. The banner disappears by itself. |
| Browser: my typing shows as dots | Input is hidden on purpose | Keep typing, or tick **Show input** for practice only. |
| Browser: the file opens as text, or a download prompt appears | The device opened it with the wrong app | Open it with a browser: right-click, then **Open with**, and choose your browser. |

## Glossary

- **Seed phrase:** 12 to 24 words that are the master key to a crypto wallet.
- **BIP39:** the standard that defines the 2048-word list and how the words are checked.
- **Bit:** a single 0 or 1. Each word becomes 11 bits.
- **Checksum:** a small check value hidden in the last word. It catches copying mistakes.
- **Entropy:** the random number your seed phrase represents. It is as secret as the words.
- **Terminal:** the window where you type commands.
- **Browser edition:** `bip39_codec.html`, the version of the tool that runs in a web browser.
