# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/3062518871/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/3062518871/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Sum up Friday 4 December 2026's world news in one image: a one-page newspaper front page ("THE WORLD TODAY") with five verified stories — Kyiv hit again on a third day of daytime strikes, more tankers hit by mines in the Strait of Hormuz, Kim Jong Un's first state visit to China in 44 years, the Pentagon confirming China's orbital weapons test, and Zelenskyy open to a ceasefire along the current front line. The program writes the image to `/output/entry.png` (1024×1024 PNG, under 1 MiB, deterministic, no network).

## Run it

```sh
python3 main.py
```

## Files

- `main.py` — the entrypoint (stdlib only): copies `assets/entry.png` to `/output/entry.png` and verifies its size and dimensions.
- `assets/entry.png` — the finished one-page image.
- `tools/render_entry.py` — the local build script (Pillow) that rendered the image from the verified news in `NEWS.md`.
- `NEWS.md` — the five stories, what was verified, and what to refresh later in the day.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
