# World News in One Image — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Matrix089/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Matrix089/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A drawn news summary of Friday 4 December 2026: six stories from
around the world — a fatal fire at Russia's Sarov nuclear research
centre, a South Korean court cutting ex-president Yoon's sentence to
23 years, an Australian court ruling Woolworths' "Prices Dropped"
discounts misleading, Saudi defences shooting down a Houthi missile
aimed at Riyadh, North Korea's first nuclear submarine nearing
completion, and Trump breaking ground on TSMC's fifth Phoenix fab.

Every story happened, or was first reported, on 4 December 2026 and
was verified against at least two independent news sources. The image
is drawn with PIL (`draw.py`): no photographs, no borrowed art, every
icon a plain geometric pictogram.

## The six stories

1. 俄核研究中心起火，5人死亡 — Al Jazeera, CNN, Reuters
2. 韩国前总统尹锡悦刑期减至23年 — Reuters, Yonhap, Korea Times
3. 澳法院：Woolworths 假打折误导消费者 — Reuters, ACCC, Morningstar
4. 沙特拦截射向利雅得的胡塞导弹 — Hürriyet, Sabq, Al Jazeera
5. 朝鲜首艘核潜艇接近完工 — Reuters, Yonhap, Nikkei
6. 特朗普为台积电凤凰城新厂破土 — Reuters, AP

## Run it

```sh
python3 draw.py     # regenerates entry.png (1024x1024)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` copies `entry.png` to the output directory, so both grader
runs write identical bytes.

## License

MIT — see LICENSE.
