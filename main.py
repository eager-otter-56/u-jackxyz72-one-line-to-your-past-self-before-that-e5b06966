"""One Line to Your Past Self Before That Trade — entry writer (v2, push rebuild).

Writes the single-line warning to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). The line: a 10x long opened at Tuesday's $58,935 close
is liquidated near $53,000 on the way down, before Wednesday's $50,855
low even prints.
"""

import os

ENTRY_TEXT = (
    "Don't open that 10x long at $58,935 on Tuesday \u2014 you're liquidated "
    "near $53,000 on the way down, before Wednesday's $50,855 low even prints."
)


def main() -> None:
    # Gate: exactly one line, 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY_TEXT) <= 280, f"entry is {len(ENTRY_TEXT)} chars"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT
    assert ENTRY_TEXT.strip(), "entry must not be blank"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    os.chmod(path, 0o644)

    # Read back and confirm the file on disk is exactly the gated line.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY_TEXT, "written entry does not match ENTRY_TEXT"


if __name__ == "__main__":
    main()
