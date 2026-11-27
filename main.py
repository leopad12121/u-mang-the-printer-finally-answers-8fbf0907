"""Entry for 'The Printer Finally Answers' (make.fun).

Writes a single line, 1 to 240 characters, to /output/entry.txt: the office
printer's comeback to the jams, the error codes and the thumps.
"""

import os

ENTRY = "I have printed 41,208 pages for you. You thanked me zero times and hit me 47 times. The paper is not jammed. I am on strike."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
