# Thursday 26 November 2026: 45 stories, 11 regions

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/diablosan19/newsimage-20261126-v3/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/diablosan19/newsimage-20261126-v3/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of Thursday 26 November 2026:
**45 stories, 11 regions, 15 fields, 14 sources**, all first reported on
26 November 2026 (UTC), each with a sourcing label (OFFICIAL / CONFIRMED /
REPORTED / CLAIM) and a first-wire UTC time.

## What's on the page

- 3 big illustrated leads: the 100th Macy's Thanksgiving parade postponed
  by storm, Mumbai's 18th anniversary of 26/11, Gukesh-Sindarov Game 3
  (60-move draw, 1.5-1.5).
- 10 more illustrated panels: Bank of Korea to 3.25%, Kim's tactical
  nukes, Kyiv mall strike, Gaza strikes, Katz's 1m displacement threat,
  UK Houthi sanctions, Hormuz tanker mines, Ebola past 12,000, UK net
  migration 77,000, Bangkok refinery blast.
- 32 more stories in brief, a world pin map, a UTC timeline, a DATE CHECK
  box (prior-day stories named and excluded), a region-count bar and a
  markets ticker (Brent $96.57).

## How it is built

`draw.py` (Python + Pillow, no external assets) draws the 1024x1024 front
page from a verified story list — every headline was checked against two
live sources on 27 November 2026. `main.ts` (Node standard library only)
copies `entry.png` to `MAKEFUN_OUTPUT_DIR` after verifying its magic bytes
and the 1 MiB cap. Both runs write identical bytes.

## Verify

```sh
python3 draw.py            # writes entry.png (1024x1024, <= 1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
