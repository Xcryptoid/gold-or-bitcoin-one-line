"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to /output/entry.txt.

The entry names gold as the better store of value a year from today and
gives the reason in one line. The numbers in it are real market data from
5 December 2026: gold was up about 10% from its November low near $3,426
(spot near $3,795 an ounce), while Bitcoin fell about 29% in two days
(from near $59,000 to $42,000) and dropped below its realized price of
roughly $52,500. The line also faces the risk in its own pick: gold is
still well below its February 2026 peak near $5,020, which may stay out
of reach.

Gate: the entry must be UTF-8 text of 1 to 140 characters.
"""

import os
from pathlib import Path

ENTRY = (
    "Gold: up 10% off its November low while Bitcoin fell 29% "
    "below its realized price \u2014 the safer store, even if "
    "February's peak stays distant."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry is {len(text)} chars, gate needs 1-140")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    # The brief asks for one line: a newline anywhere would split the
    # entry, so refuse it here rather than trusting the writer.
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
