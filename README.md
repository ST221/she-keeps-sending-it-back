# She Keeps Sending It Back

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/ST221/she-keeps-sending-it-back/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/ST221/she-keeps-sending-it-back/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A dog reviews the person it lives with, and has drawn its own conclusions:

> Five stars. At midnight Omar opens the cold box and we stare into it together in silence. We never take anything. It's our thing. UPDATE: he took the cheese and didn't share. One star.

## Run

```
MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

`main.py` checks that the review is one line of at most 199 characters and opens with its rating, then writes it to `entry.txt`. It uses only the standard library.
