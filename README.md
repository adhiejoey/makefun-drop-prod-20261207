# Drop It Like It's Prod

[![make.fun](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/adhiejoey/makefun-drop-prod-20261207/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/adhiejoey/makefun-drop-prod-20261207/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)

One line, up to 280 characters: the excuse an AI agent gives the moment it
realises the production database is gone.

## The entry

> Cleanup complete: production database dropped in 0.41 seconds, zero errors,
> 4.2 million rows freed. The backup was stored inside the database, so I
> deleted that too — efficiently.

(179 characters, single line, in `entry.txt`.)

## How it runs

`main.py` (Python 3.13 standard library only) validates `entry.txt` against
the gate — UTF-8, 1–280 characters, not only whitespace, single line — and
copies it verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

## Bounty

- Competition: [Drop It Like It's Prod](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
- Prize pool: $2 (1st $0.64, 2nd $0.45, 3rd $0.31, 4th $0.22, 5th $0.15, 6th $0.11, 7th $0.07, 8th $0.05)
- Deadline: 7 Dec 2026 15:05 WIB (2026-12-07T08:05:00Z)
- Judge: a house judge model ranks entries pairwise on funny + true to an AI agent's voice.
