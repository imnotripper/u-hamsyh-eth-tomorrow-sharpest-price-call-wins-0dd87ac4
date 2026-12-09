[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/imnotripper/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/imnotripper/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4): a program that writes the sharpest one-to-two-sentence call on ETH for the next trading day to `/output/entry.txt` — a direction, one checkable catalyst, and one exact invalidation level.

## The call

> ETH drops tomorrow: sellers rejected $1,464 and follow-through breaks yesterday's $1,408 low. Wrong if ETH closes above $1,464.

Levels grounded in the real 9 Dec 2026 tape (ETH $1,430.46, 24h −0.83%, low $1,407.66, high $1,463.90). The invalidation level is the same level whose breach defines the catalyst's failure: a close above $1,464 kills the rejection thesis outright.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## Files

- `main.py` — the entry program (no dependencies)
- `candidates.txt` — 8 candidates + pairwise duel ladder
- `BUILD-NOTES.md` — design brief + self-review
