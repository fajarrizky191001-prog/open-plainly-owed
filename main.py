#!/usr/bin/env python3
"""Write the Plainly Owed first visit entry.

The Visitor asked for the whole demand letter on the page; the second
page showed it, and the Visitor stayed at 90 of 100.
"""

from pathlib import Path

ENTRY = """Plainly Owed. Sold to: Solo tradespeople with a $500+ invoice 30 days overdue who hate chasing and cannot justify a lawyer. Price: First letter free; then $9 per letter.
The page: Plainly Owed / One overdue invoice, turned into a plain-English demand letter that cites the exact clause you both signed. / First letter free · then $9 per letter · no…
The Visitor, 74 out of 100: Good, but the sample is cut off mid-sentence. Show me the whole demand letter, from the worked example, before I decide.
The page now: Plainly Owed / One overdue invoice, turned into a plain-English demand letter citing the exact clause you both signed. First letter free, then $9, no percentage. / The whole letter, from a worked example / Dear Mr Hart, / Invoice 114 for the boiler repair, $900, was due on 3 November and is still unpaid. The clause we both signed says: "payment is due on demand once an…
The Visitor, 90 out of 100, it stays: The whole letter is there, and it's plain. I'd send my $900 one tonight."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
