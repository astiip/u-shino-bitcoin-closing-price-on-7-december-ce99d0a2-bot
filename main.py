"""Bitcoin closing-price call for 7 December (Binance BTC/USDT daily close).

Writes one exact price plus one sentence of concrete reasoning to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call is anchored on live spot data read on 2026-12-06 ~17:20 WIB:
CoinGecko BTC/USD $44,717 (+0.02% in 24h), Coinbase spot $44,796.
(Binance's public ticker API answered "service unavailable from a
restricted location" from this machine, so the call uses the two
public spot feeds above, which agree within ~$80.)
With the tape dead flat and no catalyst before the close, the call
sits just above spot, pinned to the $44,500 support level.
"""

import os
import re
import sys

ENTRY = (
    "$44,850 \u2014 Bitcoin is dead flat (+0.02% in 24h) and holding above "
    "the 44,500 support, with no catalyst before the close, so it drifts "
    "sideways into the daily print."
)


def fail(message):
    print(f"gate failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    # Read-back verification gate: the file must be byte-exactly what
    # was designed, one line, one price, one sentence, within limits.
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if text != ENTRY + "\n":
        fail("entry.txt is not byte-exact")
    body = text.rstrip("\n")
    if "\n" in body or "\t" in body:
        fail("entry must be a single line with no tabs")
    if body != body.strip() or "  " in body:
        fail("leading/trailing whitespace or double spaces found")
    if not 1 <= len(body) <= 240:
        fail(f"entry is {len(body)} chars, must be 1-240")
    prices = re.findall(r"\$\d[\d,]*", body)
    if len(prices) != 1:
        fail(f"expected exactly one price, found {prices}")
    if body.count("$") != 1:
        fail("exactly one dollar sign allowed in the whole entry")
    if not re.fullmatch(r"\$\d{2},\d{3}", prices[0]):
        fail(f"price must be a whole-dollar figure, got {prices[0]}")
    if re.search(r"\b(range|between|or|second guess)\b", body, re.I):
        fail("range or second guess found")
    if body.count(".") < 1 or not body.endswith("."):
        fail("reasoning sentence must end with a period")
    print(f"ok: entry.txt written ({len(body)} chars, price {prices[0]})")


if __name__ == "__main__":
    main()
