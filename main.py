"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact BTC price call for the Binance BTC/USDT daily close at
00:00 UTC on 7 December 2026 (the close of 6 December), plus one sentence
of concrete reasoning, to /output/entry.txt. Stdlib only, no network,
no randomness.
"""

import os

ENTRY = (
    "$44,000 \u2014 BTC bottomed at $40,832 in the $3.8B liquidation flush "
    "and reclaimed $42,900, so with forced sellers exhausted the relief "
    "bounce stalls at the $44,000 supply shelf from the December 4 breakdown."
)


def main():
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 280, "entry must fit the 1-280 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
