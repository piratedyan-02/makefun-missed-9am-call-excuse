#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Missed the 9 AM Call? Best One-Line Excuse Wins" ($2, https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09), by @piratedyan-02.
Gate: 1 to 120 characters, one line. 116 characters.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'Sorry I missed the 9 AM call — I was locked out in my pyjamas, holding bin bags, negotiating with my own front door.'

def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
