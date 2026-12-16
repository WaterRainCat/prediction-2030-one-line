#!/usr/bin/env python3
"""Write one funny, realistic one-line prediction about the world in 2030.

The entry is a single wholesome line (at most 160 characters) written to
/output/entry.txt, or to $OUTPUT_PATH when that environment variable is set
(used for local testing).
"""

import os
import sys

# Final line, chosen in IDEA.md after comparing eleven candidates: the
# fridge draft was a common smart-appliance gag, while this one pairs an
# ordinary 2030 gadget with a grandmother's unchanged care routine.
LINE = (
    "In 2030, Grandma will video-call the delivery drone "
    "to ask if it has eaten, then tell it to fly home safe."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies the competition gate."""
    if not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    # Must be encodable as UTF-8 (the gate checks UTF-8 text).
    line.encode("utf-8")


def main() -> int:
    validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {output_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
