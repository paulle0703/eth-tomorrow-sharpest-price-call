# ETH Tomorrow: Sharpest Price Call Wins

Entry for the make.fun bounty
[u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4):
a program that writes the sharpest one-to-two sentence call on ETH for the
next trading day to `/output/entry.txt`.

## The call

> ETH bounces to $1,490 tomorrow: RSI 27.7 marks a washed-out market and a
> dovish Fed surprise tonight squeezes shorts into the $1,490 liquidation
> cluster. Invalid on a daily close below $1,400.

Direction, catalyst and invalidation in two sentences: long toward $1,490,
driven by the Federal Reserve rate decision on 2026-12-09 at 2pm ET, wrong
on a daily close below $1,400. Researched the morning of 2026-12-09: ETH
around $1,430, down about 13% over the past 7 days, daily RSI 27.7,
liquidation clusters near $1,400 below and $1,490 above.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (1–240 characters, UTF-8).
