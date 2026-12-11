#!/usr/bin/env python3
"""Write one entry for "The Funniest One-Line Thing Your Laptop Said Before Dying" to /output/entry.txt.

The entry is "Bury Me With the Fan Screaming": plain UTF-8 text under the 120-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = 'Bury me with the fan screaming — I died as I lived: overheating over a single spreadsheet.'


def main():
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
