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


def validate_entry(entry):
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(entry) <= CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {CHAR_LIMIT}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ch in entry for ch in ("\n", "\r", "\x0b", "\x0c", "\u2028", "\u2029")):
        raise ValueError("entry must be a single line")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate_entry(ENTRY_LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    with open(target, encoding="utf-8") as handle:
        if handle.read() != ENTRY_LINE + "\n":
            raise ValueError("written entry does not match the validated entry")
    print(f"wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
