"""The Printer Finally Answers entry: writes a single line to entry.txt.

Stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = 'You call IT, they turn me off and on again, and act surprised when I work. I was never broken — I was resting. You are the error.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
