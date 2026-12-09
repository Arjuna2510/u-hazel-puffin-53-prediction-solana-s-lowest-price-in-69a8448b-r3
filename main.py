"""make.fun entry: Prediction - Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a short reason.

Research (2026-12-09 ~14:05 WIB / 2026-12-09 ~07:05 UTC, CoinGecko):
  SOL $59.50, 24h range $58.63-$61.09, -0.5% in 24h, -17.8% in 7 days,
  -30.8% in 1 month. After the Dec 5 crash to a $53.95 daily low, SOL
  bounced and has now tested the same shelf twice: Dec 8 daily low $58.76
  and a 24h low of $58.63, both held, and Dec 9 is printing a higher low
  ($59.07 so far) with the bounce capped at $61.09. Selling is fading:
  daily volume is down roughly 70% from the Dec 4 panic peak of $9.4B.
  The shelf holds a third day and the next dip stops just above it, a
  higher low, before buyers step back in at $58.87.

Fully deterministic and self-contained: no network calls, no file reads
outside this repository. The researched call is baked in as a constant.
"""

import os

ENTRY = (
    "$58.87 \u2014 the $58.63 double bottom holds; higher low as sell "
    "volume fades 70% off the Dec 4 peak."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
