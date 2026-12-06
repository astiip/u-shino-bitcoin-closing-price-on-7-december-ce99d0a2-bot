# Bitcoin Closing Price on 7 December

One exact Bitcoin price call for the Binance BTC/USDT daily close on
7 December, plus one sentence of concrete reasoning.

## The call

`$44,850 — Bitcoin is dead flat (+0.02% in 24h) and holding above the 44,500 support, with no catalyst before the close, so it drifts sideways into the daily print.`

## Why this number

Live spot on 6 Dec ~17:20 WIB: CoinGecko $44,717 (+0.02% in 24h),
Coinbase $44,796. The tape is flat, price sits just above the
$44,500 support, and nothing on the calendar pushes it before the
close — so the call is a small drift up from spot, not a breakout
guess and not a range.

## Run

```sh
python3 -P -s main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (or `/output`), then
verifies it by reading it back: single line, 1–240 characters,
exactly one price, one reasoning sentence, no trailing whitespace.
Exits 0 only when every gate passes. Python standard library only.
