#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes one dry changelog line for Planet Earth v2.0 to
/output/entry.txt. The line is fixed text: deterministic, a single
line, well inside the 1-180 character gate.
"""

import os

ENTRY = "Fixed: your phone now dies at 1% instead of 20%. The previous behavior was not a bug; it was optimism."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 chars.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
