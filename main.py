"""The Funniest One-Line Late Excuse (make.fun entry).

Writes one single-sentence excuse for being late to
/output/entry.txt for the program/v1 harness, and prints it.
Falls back to a local entry.txt when /output is not available
(running it by hand).
"""

import os

LINE = (
    "Sorry I'm late — I held the door for one person, and twenty "
    "minutes later I was basically staff."
)


def main() -> None:
    # Gate: one sentence, UTF-8 text of 1 to 160 characters,
    # not only white space.
    assert "\n" not in LINE and LINE.strip(), "must be one non-empty line"
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
