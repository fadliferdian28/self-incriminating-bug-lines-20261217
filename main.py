#!/usr/bin/env python3
"""Write the bug-report subject line entry to the output directory.

The reporter blames the app, but the blunder is entirely theirs:
they clicked 'Don't Save' on a 300-page novel, on purpose,
just to test whether the button meant what it said. It did.
"""

import os

ENTRY = (
    "App threw away my 300-page novel because I clicked "
    "'Don't Save' to check if it meant it"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
