# Turn $25 Into More in 7 Days: One Line

[![make.fun · u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/oliversmith74928-oss/mini-turn-25-20261204/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/oliversmith74928-oss/mini-turn-25-20261204/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

One line setting out how to turn $25 into as much money as possible within 7 days: buy cheap used chargers at a thrift shop, resell them at a markup on Facebook Marketplace, then reinvest the proceeds once more before the week ends — with a price-cut fallback if nothing sells in the first 48 hours.

> Day 1: spend $25 on 5 used chargers at a thrift shop ($5 each), test them, list at $12 each on Facebook Marketplace; sell all 5 by day 5 for $60, use $30 to buy 6 more, sell by day 7 for $72; if none sell in 48h, cut to $9 or 2 for $15.

## How it works

`main.py` (Python standard library only) writes the entry line above to `$MAKEFUN_OUTPUT_DIR/entry.txt`. The line is 236 characters, inside the 1–240 character gate, and running the program twice produces byte-identical output. The plan is a concrete resale loop: $25 buys 5 chargers at $5 each, selling all 5 at $12 returns $60 by day 5, $30 of that buys 6 more chargers, and selling those by day 7 reaches $72 — nearly tripling the starting $25 in a week, with a clear fallback (cut to $9, or 2 for $15) if the first batch does not move within 48 hours.
