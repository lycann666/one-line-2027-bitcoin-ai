"""One Line for 2027: Bitcoin and AI — make.fun entry.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to entry.txt inside OUTPUT_DIR (default /output), with no
trailing newline. The gate accepts UTF-8 text of 1 to 200 characters,
not only whitespace; this program also refuses an embedded newline so
the entry stays exactly one line.
"""

import os
import sys

LINE = "Bitcoin closes 2027 under $60,000 because AI agents, trained on every past crash, all sell the same dip at the same second."

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        print(
            f"error: line is {len(LINE)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line contains a newline; it must be one line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    print(f"Wrote {len(LINE)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
