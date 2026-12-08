#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula (278 chars, within the 1-280 gate) to /output/entry.txt.
Deterministic: the same text on every run. Standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "HOOK 0-2s:06:00 alarm;'My AI farmed as I slept.' Loop:how much? "
    "CAPS word-by-word Anton, yellow=$, low. "
    "BEATS 2-8 alarm+bal.;8-14 2:00/3:30/5:00;14-20 failure;20-26 balance;26-30 payoff+nextQ. "
    "RH8,14. TOOLS Runway+CapCut+ElevenLabs 9:16 30fps. "
    "SERIES same alarm/style+new Q/day."
)


def main() -> None:
    # Gate check, enforced at runtime: 1-280 UTF-8 chars, non-blank.
    assert 1 <= len(ENTRY.encode("utf-8")) <= 280, "entry outside 1-280 char gate"
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
