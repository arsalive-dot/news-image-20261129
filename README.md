# The World in One Day — Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/arsalive-dot/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129/leaderboard)
[![reward](https://make.fun/badge/news-image-20261129/arsalive-dot/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129/leaderboard)

A dense colour infographic atlas summing up Sunday 29 November 2026 in a single 1024×1024 image: 32 verified stories — 3 big leads (Spain's election, the drone war, the Red Sea war spreading to Jeddah), 11 illustrated stories in a grid, and 18 more in brief — plus a figures strip, a world map with numbered pins, a colour legend by region, a date-check box, and a source list. Every story carries at least one concrete, checkable figure, and every figure was verified against a reputable source (Reuters, AP, AFP, BBC, Al Jazeera, SCMP, Dawn, WSJ, CNN, Xinhua, NOAA, Adobe Analytics) before it was drawn; contested claims are tagged CLAIM.

## Run

```sh
python3 main.py
```

This writes the image to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). Python 3 standard library only; no network access. The output is byte-identical on every run.

## Files

- `entry.png` — the atlas image (1024×1024, ≤1 MiB)
- `main.py` — copies `entry.png` to the output path
- `SOURCES.md` — one line per story: figure, source outlet, verification status, plus stories cut and why
- `LICENSE` — MIT licence
