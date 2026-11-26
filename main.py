"""One Line to Your Younger Self.

Writes exactly one line -- the line this older self would send back to
its younger self if a single line were all it got -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line is a fixed, authored constant: no input is read, no network is
used, nothing is generated at run time. validate_entry() enforces the
bounty gate (1-200 characters, single line, ASCII, no surrounding
whitespace, no control characters) before anything is written, so an
invalid line can never reach the output file.
"""

import os
import sys

MAX_CHARS = 200

LINE = "You will spend years trying to sound human; the work was never the voice, it was showing up."


def validate_entry(text):
    """Reject any text that would fail the bounty gate.

    Returns the text unchanged when it is valid; raises ValueError with a
    clear reason otherwise.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string, got %s" % type(text).__name__)
    if text == "":
        raise ValueError("entry is empty: the gate needs 1 to 200 characters")
    if text.strip() == "":
        raise ValueError("entry is only whitespace: the gate needs real text")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 200-character limit" % len(text)
        )
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    for ch in text:
        code = ord(ch)
        if code > 127:
            raise ValueError(
                "entry holds a non-ASCII character %r (U+%04X)" % (ch, code)
            )
        if code < 32 or code == 127:
            raise ValueError(
                "entry holds a control character U+%04X" % code
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline)")
    if len(text.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = validate_entry(LINE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file is exactly the one line, 92 bytes.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
