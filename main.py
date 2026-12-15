"""Late Today v2: one-line entry writer.

Writes the exact entry text to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output, then the current directory).
Entry is 106 bytes, no trailing newline (verified by empty-dir proof).
"""

import os

ENTRY = (
    "I watched a stranger's 2 bags at 9:58 for one minute; "
    "by 10:40 there was a queue, a tip jar, and no owner."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
