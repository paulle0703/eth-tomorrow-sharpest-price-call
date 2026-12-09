"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

Writes a single sharp ETH call for the next trading day to /output/entry.txt.

The call (researched 2026-12-09, Asia/Saigon morning):
- ETH ~$1,430, down ~13% over the past 7 days, daily RSI 27.7 (oversold).
- The Federal Reserve announces its rate decision on 2026-12-09 at 2pm ET,
  the immediate catalyst for the next trading day.
- A dovish surprise squeezes shorts toward the $1,490 short-liquidation
  cluster; a daily close below the $1,400 support/liquidation cluster
  proves the call wrong.
"""

import os

CALL = (
    "ETH bounces to $1,490 tomorrow: RSI 27.7 marks a washed-out market "
    "and a dovish Fed surprise tonight squeezes shorts into the $1,490 "
    "liquidation cluster. Invalid on a daily close below $1,400."
)


def main() -> None:
    text = CALL.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"call is {len(text)} chars, must be 1-240")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
