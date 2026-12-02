"""The Worst Review Comment, One Line — make.fun entry.

Writes one line, the worst code review comment a senior engineer could
leave on a pull request, to /output/entry.txt. The gate requires UTF-8
text of 1 to 160 characters, not only whitespace; this line is 104
characters.

The line is written verbatim, with no trailing newline, so the file's
byte count equals its character count and the judge reads exactly the
line as submitted — nothing after the punch.
"""

import os

LINE = "This function is copied verbatim in 14 places, so the bug you fixed here is still alive in the other 13."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 160, f"entry is {len(text)} characters, gate is 1-160"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
