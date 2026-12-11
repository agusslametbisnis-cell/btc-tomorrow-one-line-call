#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — entry program.

Writes a single sentence (<=160 chars) with an exact BTC/USD closing
price for tomorrow and the one catalyst behind it to /output/entry.txt.

Call (written 2026-12-10, BTC ~$49,000, having reclaimed $50,000
intraday after the Fed's December rate decision): BTC pushes higher
through $50,000 as spot ETF inflows accelerate on the post-Fed-hike
tape. Exact close call: $51,250.
"""

import os
from pathlib import Path

ENTRY = (
    "BTC closes tomorrow at $51,250, breaking above $50,000 "
    "as spot ETF inflows accelerate after the Fed's December rate hike."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    # Scorer validity: not only white space, single line.
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
