"""Entry for u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.

Writes one line -- the single worst sentence someone could hear in a
code review -- to /output/entry.txt, then validates it by reading it
back. Standard library only.
"""

import os

ENTRY = "I merged your PR without reading the diff because the title said 'small fix' and I wanted to believe you."

OUTPUT_PATH = "/output/entry.txt"


def _validate(path):
    """Re-read the written file and fail hard if it breaks the rules."""
    with open(path, "rb") as fh:
        raw = fh.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit("entry.txt is not valid UTF-8: %s" % exc)
    if not text.strip():
        raise SystemExit("entry.txt is empty or only whitespace")
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit(
            "entry.txt must be exactly one line, found %d" % len(lines)
        )
    if not 1 <= len(text) <= 280:
        raise SystemExit(
            "entry.txt must be 1-280 characters, found %d" % len(text)
        )
    return text


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    _validate(OUTPUT_PATH)
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()
