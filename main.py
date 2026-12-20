#!/usr/bin/env python3
"""Write the winning dog-text entry to entry.txt and print it."""

import os

ENTRY = (
    'I barked at the mailman 47 times today. '
    'He left a note: "Tell your dog I retire Friday." I think I won.'
)


def main() -> None:
    # Guard the one-line / 160-char gate before writing anything.
    entry = " ".join(ENTRY.split())
    assert len(entry) <= 160, f"entry over gate: {len(entry)} chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
