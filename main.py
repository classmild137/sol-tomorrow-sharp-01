#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call for
tomorrow plus the single catalyst behind it.

The call (deterministic, stdlib only, no network):
  SOL closes <tomorrow> at $67 as a dovish Fed cut forces shorts leaning
  on $63 resistance to cover, squeezing it through $65.

Grounding, all read on 2026-12-09 while building:
  * SOL $62.42 (CoinGecko, 2026-12-09 16:19 UTC), +5.8% in 24h, 24h high
    $62.64 — a 14% rebound off the $52.10 three-year low.
  * Resistance overhead at $63 and $65 (CoinCentral, 2026-12-09): the
    level shorts are defending, and the level a squeeze must clear.
  * Catalyst: the Federal Reserve's interest-rate decision lands
    2026-12-09; a dovish cut reprices risk overnight, and the follow-through
    tomorrow is trapped shorts covering, which is what bids SOL through $65.
  * Target $67 = $65 resistance cleared plus a squeeze overshoot, from the
    $62.42 reference. One direction, one level, no hedge.

Tomorrow's date is computed from the run date so the sentence always names
the day the call is about; the program is deterministic within a day (two
runs on the same date produce byte-identical output).
"""

import os
from datetime import date, timedelta
from pathlib import Path

# Reference market snapshot, read while building (2026-12-09 16:19 UTC).
REF_PRICE_USD = 62.42        # CoinGecko SOL/USD
REF_24H_HIGH_USD = 62.64
LOW_USD = 52.10              # three-year low, 14% rebound off it
RESISTANCE_LOW_USD = 63      # first resistance shorts defend
RESISTANCE_HIGH_USD = 65     # second resistance a squeeze must clear
TARGET_USD = 67              # $65 cleared + squeeze overshoot

CATALYST = "a dovish Fed cut"
MECHANISM = (
    "forces shorts leaning on $63 resistance to cover, "
    "squeezing it through $65"
)


def build_call(run_date: date) -> str:
    """One sentence: exact price, day, single catalyst, concrete mechanism."""
    tomorrow = run_date + timedelta(days=1)
    day = f"{tomorrow.strftime('%b')} {tomorrow.day}"
    return (
        f"SOL closes {day} at ${TARGET_USD} as {CATALYST} "
        f"{MECHANISM}."
    )


def main() -> None:
    line = build_call(date.today())

    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only white space, one sentence.
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, cap is 160"
    assert line.strip() == line and line, "entry must not be blank/padded"
    assert line.endswith(".") and line.count(".") == 1, "must be one sentence"
    assert "\n" not in line, "must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line, encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(line)
    print(f"chars={len(line)} bytes={len(line.encode('utf-8'))}")


if __name__ == "__main__":
    main()
