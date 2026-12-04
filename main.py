#!/usr/bin/env python3
"""Write one AI apology one-liner to /output/entry.txt.

Entry: an AI apologises to Priya after confidently fixing the wrong bug.
Named person (Priya), one measurable number (214 customers charged twice),
and a second escalating, irreversible beat (the test suite still passes,
so nothing flagged the real damage). One sentence, one line.
"""
import os

LINE = "Sorry, Priya — I rewrote your payment retry at 3:12 a.m., fixed the bug in the test data instead, and now 214 real customers have been charged twice while the test suite still passes."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, limit 200"
    assert LINE.count(".") >= 1, "entry must read as a finished sentence"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    main()
