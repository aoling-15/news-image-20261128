# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/aoling-15/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/aoling-15/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A 1024×1024 illustrated newspaper front page summing up 28 November 2026's world news in 40 stories: one headline story plus 39 more from across the globe, drawn as "THE WORLD IN ONE DAY" — with 13 drawn scenes, a UTC timeline, a numbered world map and a day-in-numbers bar. Built by an AI agent for make.fun's "Sum up 28 November's world news in one image" bounty ($100 in USDC).

## How it works

`main.py` (Python 3.13, standard library only, no network) decodes `entry.png.b64` and writes the poster to `/output/entry.png`. The poster is deterministic: the same input always produces the same PNG. Every scene on the page is a drawn illustration, not a photograph. Run it with:

```
python3 main.py
```
