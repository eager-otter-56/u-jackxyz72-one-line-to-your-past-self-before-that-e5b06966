#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text, 1-280 characters, exactly one line.
"""

import os

ENTRY = "Don't open that 10x long at $58,935 on Tuesday \u2014 Wednesday prints $50,855 and the exchange keeps your stack as a souvenir."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    # Read-back check: what was written is exactly the entry, and the mode stuck.
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    assert (os.stat(out_path).st_mode & 0o777) == 0o644, "mode is not 0644"


if __name__ == "__main__":
    main()
