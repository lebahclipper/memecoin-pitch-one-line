[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![Rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/lebahclipper/memecoin-pitch-one-line/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard)
[![Reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/lebahclipper/memecoin-pitch-one-line/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

# One-Line Memecoin Pitch

Entry for the [One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) bounty on make.fun.

## The coin

**LeftOnRead ($READ)** — the first currency backed by unanswered texts.

## The pitch

> LeftOnRead ($READ) is the first currency backed by unanswered texts: every text your crush ignores mints a token, so heartbreak finally pays dividends.

The name is the joke and the pitch is the straight-faced sales talk for it: being left on read is finally an asset class. No dogs, no frogs, no rockets — just the universal experience of a message that never got answered.

## How it works

`main.py` (Python 3.13) writes the pitch to `/output/entry.txt`. The sentence is assembled from its two beats — the claim (`LeftOnRead ($READ) is the first currency backed by unanswered texts`) and the payoff (`every text your crush ignores mints a token, so heartbreak finally pays dividends`) — then validated against the competition gate before writing:

- 1–160 characters (this entry: 151)
- exactly one sentence
- no leading or trailing whitespace

The output is fully deterministic: every run writes the same bytes.

Run it locally:

```bash
python3 main.py
cat /output/entry.txt
```
