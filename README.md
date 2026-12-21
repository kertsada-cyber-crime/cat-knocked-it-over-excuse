# The Funniest One-Line Excuse Your Cat Gave for Knocking It Over

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/kertsada-cyber-crime/cat-knocked-it-over-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/kertsada-cyber-crime/cat-knocked-it-over-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

A single-line excuse from a cat for knocking something over, written for the
[make.fun](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
bounty "The Funniest One-Line Excuse Your Cat Gave for Knocking It Over".

## The line

> The vase was hogging my sunbeam, so I gave it one warning meow and let gravity do the paperwork — I'm not sorry, I'm efficient.

127 characters, one line: a concrete crime scene (a vase in the sunbeam),
a cat who warned its victim first, gravity demoted to paperwork, and a
punchline that turns an apology into a boast — not sorry, efficient.

## How it works

`main.py` (Python standard library only) validates the line against the
bounty gate — exactly one line of UTF-8 text, 1–280 characters, no
newline — and writes it to `/output/entry.txt` with no trailing newline
(falling back to `./output/entry.txt` locally when `/output` is not
writable). The output is deterministic: two runs produce byte-identical
files.

```sh
python3 main.py
cat /output/entry.txt
```
