#!/usr/bin/env python3
"""BTC Tomorrow price call (make.fun program/v1).

Deterministic, no network: writes one sharp BTC call for Dec 9 to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
"""

import os

ENTRY = (
    "BTC closes Dec 9 at $47,600: spot $47,535 after Dec 6's $43,042 close, "
    "Dec 7 $46,403 (+7.8%) and Dec 8 $47,418 (+2.2%), so the bounce is stalling "
    "as the 24h high $48,144 probed the 38.2% retrace of the $59,640-$40,833 "
    "crash ($48,017) and fell $600, sellers defending the shelf. "
    "Wrong on a 4h close above $48,200."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
