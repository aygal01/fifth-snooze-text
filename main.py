"""The funniest one-line text from an alarm clock after the fifth snooze.

Writes the single line to /output/entry.txt (when that directory is
available, as in the grader) and prints it to stdout.
"""

import os

# Midnight-you made big promises. Five snoozes later, the blanket replied.
LINE = (
    "Midnight you set me like a new person. Five snoozes later, "
    "the blanket has custody and your 9am meeting is just a rumor."
)


def main() -> None:
    assert len(LINE) < 140, f"line is {len(LINE)} chars, must be under 140"
    assert "\n" not in LINE, "entry must be a single line"

    output_dir = "/output"
    if os.path.isdir(output_dir) and os.access(output_dir, os.W_OK):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
