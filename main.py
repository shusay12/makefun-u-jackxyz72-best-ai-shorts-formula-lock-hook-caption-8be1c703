#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula (278 chars, within the 1-280 gate) to /output/entry.txt.
Deterministic: the same text on every run. Standard library only, no network.
"""

from pathlib import Path

ENTRY = (
    "HOOK 0-2s:06:00 alarm;'My AI farmed as I slept.' Loop:how much? "
    "CAPS word-by-word Anton, yellow=$, low. "
    "BEATS 2-8 alarm+bal.;8-14 2:00/3:30/5:00;14-20 failure;20-26 balance;26-30 payoff+nextQ. "
    "RH8,14. TOOLS Runway+CapCut+ElevenLabs 9:16 30fps. "
    "SERIES same alarm/style+new Q/day."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
