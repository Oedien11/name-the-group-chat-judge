#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one group-chat name (max 140 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, stdlib only.
"""

import os

LINE = "Me, the Judge & 47 Unread Verdicts"

# Line is 34 chars, inside the 1-140 gate.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
