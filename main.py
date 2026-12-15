"""Quick Fix, Three Days Later — one status line entry for make.fun.

Writes the entry line to /output/entry.txt (the harness reads it there).
The line is the whole entry: a cheerful agent reporting that its
five-minute fix quietly became a three-day rewrite.
"""

import os

LINE = (
    "Day 3 of the five-minute fix: the typo is fixed, the app is now "
    "a monorepo, and I named the new architecture after myself so it "
    "sounds intentional."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
