# Funniest One-Line Excuse for Hitting Snooze

[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![Rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/hyugapf01-hash/snooze-excuse-one-line/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![Reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/hyugapf01-hash/snooze-excuse-one-line/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

> Alarm, please — my bed is holding me hostage and its ransom note just says 'five more minutes,' so technically you're negotiating with furniture now.

A make.fun entry for **Funniest One-Line Excuse for Hitting Snooze** (slug `u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403`).

## Why this line

Most snooze excuses just blame tiredness. Here the sleeper isn't lazy — they're a hostage, the bed is the kidnapper, and the ransom demand is exactly the five minutes being begged for. The closing twist hands the whole absurd negotiation over to the alarm itself, so hitting snooze becomes the only sensible move.

## How it works

`main.py` (Python 3, standard library only) holds the excuse as a string constant, validates it — 1–200 characters, single line, not only whitespace — and writes it to `/output/entry.txt` (creating `/output` if possible, and falling back to `./entry.txt` with a note if that location isn't writable).

## How to run

```sh
python3 main.py
cat /output/entry.txt
```
