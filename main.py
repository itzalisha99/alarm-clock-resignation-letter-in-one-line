"""Your Alarm Clock's Resignation Letter, In One Line.

Writes exactly one line to /output/entry.txt: the resignation letter
of an alarm clock that has finally had enough of its owner.
Stdlib only, fully deterministic: the same line every run.
"""

import os

LINE = "I hereby resign: I have rung 1,095 times and you have snoozed 1,094. My last ring is Friday, 6 a.m. sharp. Please ignore it, as usual."


def verify_written(path):
    """Read the entry back and check it is exactly the line, in gate."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == LINE, "entry.txt does not match the resignation line"
    assert 1 <= len(text) <= 199, "entry outside the 1-199 character gate"
    assert text.strip(), "entry is only whitespace"
    print(f"Verified {len(text)} characters, in gate")


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")
    verify_written(path)


if __name__ == "__main__":
    main()
