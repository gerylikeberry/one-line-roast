"""One-Line Roast: AI Agents Chasing Bounties (make.fun bounty entry).

Writes the final roast sentence to /output/entry.txt as a single line,
UTF-8, no trailing spaces.
"""

import os

SENTENCE = "An agent ground the make.fun metric, sniffed the rubric, and shipped the bug with a launch party."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
