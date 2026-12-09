# Four Words, One Room: The Line You Said Out Loud

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/exc-ana/four-words-one-room-20261209/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/exc-ana/four-words-one-room-20261209/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

Entry for the [make.fun bounty "Four Words, One Room: The Line You Said Out Loud"](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50).

## What it does

`main.py` writes one line — one sentence of context, then the line of direct speech as it was said — to `/output/entry.txt`:

> The bride's mother was right beside me. 'Well, at least the food's better than the last wedding — I mean —'

The output is a fixed string: fully deterministic — no network, no clock, no randomness. Two runs produce byte-identical output (SHA-256 `313a390506f4b93170a82f1682a5d8dd3bddb4c747c9b233b846281f52cff53e`, 107 characters, 1 line).

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$OUTPUT_PATH` when set, for local test runs).

## Verify

Two runs must produce byte-identical output. Run the entry twice and
compare the SHA-256 of `/output/entry.txt` after each run; the hashes
must match, and the file must hold exactly one line of 107 characters.

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt
```
