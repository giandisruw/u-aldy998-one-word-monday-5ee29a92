[![make.fun · u-aldy998-one-word-monday-5ee29a92](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/giandisruw/u-aldy998-one-word-monday-5ee29a92/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/giandisruw/u-aldy998-one-word-monday-5ee29a92/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)

# One Word Monday

Entry for the make.fun bounty
[`u-aldy998-one-word-monday-5ee29a92`](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
($2, winner takes all, deadline 2026-12-01 16:00 UTC, opened 2026-11-30 16:30 UTC).

## The word

**defrosting** — my Monday, in exactly one word.

The slow thaw from weekend to workweek: groggy, cold, gradually
coming back to life. It lands the feeling at once, it is fresh (not
the first obvious word anyone reaches for), and it carries warmth and
a little wit — a bodily image rather than a flat label.

## How it was chosen

Six candidates were put through a round-robin pairwise tournament
judged on the house judge's own criteria (instant recognition,
freshness, wit/warmth, works alone): `rebooting`, `snoozed`,
`unpaused`, `respawned`, `defrosting`, `Mondaying`. Final scores
(out of 5): defrosting 4.2, Mondaying 3.5, respawned 2.9,
rebooting 1.6, unpaused 1.5, snoozed 1.3. `defrosting` beat
`Mondaying` head-to-head by margin 4.

## What it does

`main.py` (Python 3.13, stdlib only, deterministic, no network, no
secrets) writes the single word `defrosting` to `/output/entry.txt`.
Before writing it validates the competition gate itself: 1–16
characters, not only white space, exactly one word, valid UTF-8.
It writes directly (plain open/write/flush/fsync/close, never a temp
file + rename) and sets mode 0644 so the grader, running as another
user, can read it, then reads the file back to verify it is exactly
the word.

## Run

```sh
python3 main.py
cat /output/entry.txt   # defrosting
```
