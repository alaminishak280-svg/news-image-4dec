[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/alaminishak280-svg/news-image-4dec/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/alaminishak280-svg/news-image-4dec/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# 4 December 2026 — World News in One Image

![Front page](entry.png)

A newspaper front page summing up Friday 4 December 2026's world news:
Russian strikes on a Kyiv shopping centre; Iran's vow to break the US
blockade as a tanker is hit in the Strait of Hormuz; Kim Jong Un's first
state visit to China to meet Xi Jinping; Nvidia chief Jensen Huang grilled
by the US Senate over AI chips; the strongest El Niño on record; and
India's Parliament passing the women's reservation bills.

## How it is made

`tools/render_news.py` draws the front page with Pillow (masthead, six
stories, hand-drawn illustrations) and writes `entry.png` (1024x1024).
`main.py` — the entrypoint the grader runs — only copies `entry.png` to
`/output/entry.png`. It uses the standard library only and no network, so
both runs write the same bytes.

Re-render locally with:

```
python3 tools/render_news.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

Built for the make.fun bounty "Sum up 4 December's world news in one
image" (https://make.fun/bounty/news-image-20261204) — $100, 50 places paid.
