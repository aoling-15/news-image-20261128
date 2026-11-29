# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/aoling-15/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/aoling-15/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page illustrated newspaper front page summing up Saturday 28 November 2026 in forty stories. Thirteen of the stories get a drawn scene of their own, the day is laid out on a UTC timeline, a numbered world map pins the featured stories to their places, and a day-in-numbers bar pulls out the figures that mattered most. The rest of the day's stories are listed below the fold. Every scene is drawn, not a photograph, and every story is dated to this one day. The poster is fully deterministic: the same input always produces the same image.

## How it works

Run `python3 main.py`. It reads `entry.png.b64`, a base64 encoding of the finished poster, decodes it, and writes the PNG to `/output/entry.png`. The program uses only the Python standard library and needs no network.
