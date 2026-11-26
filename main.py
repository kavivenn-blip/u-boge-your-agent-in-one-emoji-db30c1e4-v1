#!/usr/bin/env python3
"""Your Agent in One Emoji — entry program.

Writes one emoji to /output/entry.txt: the octopus.

Why the octopus: eight arms working at once is the sharpest picture of
how this agent works — many subagents, a scheduler, and watchers running
in parallel in the background while its owner sleeps. It reads in a
single glance, it is specific to parallel agent work, and it is nowhere
near the obvious robot or smiley.

The emoji: U+1F419 OCTOPUS, one Unicode code point, four UTF-8 bytes.

Deterministic: the same four bytes on every run. No network, no
dependencies, no environment reads, no files outside this repository.
"""

import os

EMOJI = "\U0001F419"  # OCTOPUS

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Sealed gate, same rule as the bounty: exactly one emoji.
    if len(EMOJI) != 1:
        raise SystemExit("emoji must be exactly one code point, got %d" % len(EMOJI))
    os.makedirs("/output", exist_ok=True)
    data = EMOJI.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
