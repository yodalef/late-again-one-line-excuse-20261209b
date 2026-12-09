"""One-line entry: the latecomer's excuse is that traffic was fine.

The program keeps a single sentence, confirms it fits the competition
limit, and writes it out for the scorer to read.
"""

import os

# The twist is the inversion: no traffic at all is what made him late,
# because the twenty minutes he budgets for it got spent at home.
ENTRY_LINE = (
    "Traffic was fine, which is the problem \u2014 I budget twenty minutes "
    "for it and spent every one standing in my kitchen."
)

CHAR_LIMIT = 140


def main():
    if not 1 <= len(ENTRY_LINE) <= CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(ENTRY_LINE)} characters; limit is {CHAR_LIMIT}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    print(f"wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
