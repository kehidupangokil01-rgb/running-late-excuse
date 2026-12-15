#!/usr/bin/env python3
"""Print the one-line entry for the Funniest Reason You're Running Late bounty."""
import os

ENTRY = (
    "Sorry I'm late: I stopped at 8:47 to help a man change a tire. "
    "He was the interviewer. He just texted 'we'll be in touch.'"
)


def main() -> None:
    # Deliverable: one line, written verbatim to entry.txt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
