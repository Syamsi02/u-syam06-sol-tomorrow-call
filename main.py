"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry by @syam06.

Writes one short SOL price call for tomorrow (5 Dec 2026) to
/output/entry.txt: a concrete target, the market thesis behind it, and a
checkable invalidation level.

Grounding (live, 4 Dec 2026 ~17:05 WIB, CoinGecko):
  SOL $66.48 (+1.47% 24h), 24h range $62.75-$70.63.
  BTC $52.2k after a ~12% flush, low $50.7k held and reclaimed.
"""

import os

ENTRY_TEXT = (
    "SOL $69 by the end of 5 Dec 2026: after flushing to $62.75, SOL "
    "reclaimed $66.50 while BTC held above $50k, so the bounce extends "
    "toward the $70.60 prior high. Wrong if SOL closes below $62.75 "
    "\u2014 losing that low reopens the flush."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= 300):
        raise SystemExit(f"entry must be 1-300 chars, got {len(text)}")
    if text != text.strip() or not text:
        raise SystemExit("entry must be non-blank text")
    # The call is two sentences: target + thesis, then invalidation.
    if text.count(".") + text.count(":") < 1:
        raise SystemExit("entry lost its structure")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
