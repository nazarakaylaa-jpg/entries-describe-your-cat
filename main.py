"""Describe Your Cat in One Line.

Writes one line describing Milo, a one-eyed orange tabby, to
/output/entry.txt. The line must be a single line of 1-200 characters.
"""

import os

ENTRY = (
    "Milo is a one-eyed orange tabby who screams at the fridge at 3 a.m., "
    "steals socks, and sleeps on my laptop exactly where the code was."
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, no trailing newline: the file is the entry.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and re-check, mirroring the house gate (UTF-8, 1-200 chars).
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "round-trip mismatch"
    assert 1 <= len(back) <= 200 and back.strip(), "gate check failed"


if __name__ == "__main__":
    main()
