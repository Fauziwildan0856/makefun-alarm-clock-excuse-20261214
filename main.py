#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Alarm Clock
Gave for Not Waking You.

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output), then reads it back and verifies the gate rules: exact match,
single line, 1-200 characters, no leading/trailing whitespace, and the
required concrete phrases present. Exits 0 only if every check passes.
"""

import os
import sys

ENTRY = (
    "I did ring at 7 — you snoozed me in 0.8 seconds, a personal best, "
    "so I recorded it as your morning workout and stood down."
)

REQUIRED_PHRASES = ("ring at 7", "snoozed", "0.8 seconds", "personal best")
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as fh:
        written = fh.read()

    # The concrete details must also land in story order (ring -> snooze ->
    # timing -> record), so a scrambled edit cannot pass on presence alone.
    positions = [written.find(p) for p in REQUIRED_PHRASES]
    phrases_in_order = all(pos >= 0 for pos in positions) and positions == sorted(
        positions
    )

    checks = {
        "exact match": written == ENTRY,
        "single line": "\n" not in written and "\r" not in written,
        "length within 1-200 chars": MIN_CHARS <= len(written) <= MAX_CHARS,
        "no edge whitespace": written == written.strip(),
        "required phrases present": all(p in written for p in REQUIRED_PHRASES),
        "required phrases in story order": phrases_in_order,
        "no double spaces": "  " not in written,
        "ends with terminal punctuation": written.endswith((".", "!", "?")),
    }

    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        print(f"FAIL: {', '.join(failed)}", file=sys.stderr)
        return 1

    print(f"OK: entry.txt written ({len(written)} chars) to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
