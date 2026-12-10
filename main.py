#!/usr/bin/env python3
"""BTC Tomorrow: the sharpest one-line BTC/USD close call for 11 December 2026.

Writes the call to /output/entry.txt (one sentence, 156 characters).
The call: Bitcoin closes at $51,400 on 11 December 2026, driven by the
post-Fed-hike rebound holding above $50,000 and short covering pushing
through the $50,680 resistance level.

Grounding (checked 10 December 2026, ~01:15 UTC): BTC ~$49,700-$50,400,
9 December close $49,342, 24h high $51,100, Fed raised 25bp to 4.25% on
9 December, BTC dipped to ~$49,400 on the announcement then reclaimed
$50,000; resistance $50,680, support $48,000.
"""

import os

MAX_CHARS = 160

ENTRY = (
    "Bitcoin closes at $51,400 on 11 December as the post-Fed-hike "
    "rebound holds above $50,000 and short covering pushes it through "
    "the $50,680 resistance level."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
