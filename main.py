"""Funniest One-Line Excuse for Being Late.

Writes a single line (at most 200 characters) to $OUTPUT_DIR/entry.txt
(default /output/entry.txt): the funniest excuse for being late.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my GPS rerouted me through a farmer's market, "
    "a wedding, and what I can only describe as a goose uprising."
)


def main() -> None:
    # Gate check, mirroring the competition's sealed scorer: the entry must
    # be UTF-8 text of 1 to 200 characters, not only white space, one line.
    if not (1 <= len(EXCUSE) <= 200):
        raise ValueError(f"excuse is {len(EXCUSE)} chars, must be 1-200")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be a single line")
    if not EXCUSE.strip():
        raise ValueError("excuse must not be only white space")

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
