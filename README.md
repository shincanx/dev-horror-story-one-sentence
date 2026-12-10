# The One-Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/c/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/shincanx/dev-horror-story-one-sentence/rank.svg)](https://make.fun/c/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/shincanx/dev-horror-story-one-sentence/reward.svg)](https://make.fun/c/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Entry for the [make.fun](https://make.fun) bounty
[The One-Sentence Dev Horror Story](https://make.fun/c/u-pad1221-the-one-sentence-dev-horror-story-767a61c9):
a program that writes one horror story for developers in exactly one
sentence of no more than 200 characters to `/output/entry.txt`.

## The story

> The bug never reproduced in staging, so I added a log line to production
> to catch it, and the log line turned out to be the bug.

128 characters, one sentence. The production-only bug is a real developer
nightmare, and the payoff lands the scare: the very instrument added to
catch the bug *was* the bug.

## Run

```sh
python3 main.py
```

Writes the story to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
