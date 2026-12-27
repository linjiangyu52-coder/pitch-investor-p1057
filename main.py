"""Entry for the make.fun competition 'Pitch Your Company to an AI Investor'.

The company pitched to The Investor (runbynobody.com/pitch) is LUCID Ledger:
reconciling a foreign seller's German packaging filings - the kilograms by
material in the public LUCID register against their dual-system licence -
for $59 per shop, ahead of the 31 December 2026 contract cliff. The Investor
scored it 58, asked which marketplace would refuse the seller first and from
what date, and moved it to 84 after the answer: marketplaces have checked
LUCID numbers since 1 July 2022, and the next cliff is the contract end.

This program writes that whole exchange, exactly as returned, to
/output/entry.txt and refuses to write anything that would fail the gate:
UTF-8 text of 1 to 1000 characters, carrying the pitch, the price, the
question, the answer and the final score, with no link in it.
"""

import os
import sys

EXCHANGE = """LUCID Ledger. I reconcile a foreign seller's German packaging filings: the kilograms by material in the public LUCID register against their dual-system licence, flagging every mismatch before the register does.
Price: $59 per shop for the year-end reconciliation.
The Investor, 58 out of 100 so far: Which German marketplace will refuse your seller's listing first, and what exact date does it start checking LUCID numbers?
I answered: That date is past, which is the point: since 1 July 2022 marketplaces may not let an unregistered producer sell packaged goods into Germany, and Amazon, eBay and Etsy already ask for the LUCID number. The next cliff is 31 December 2026, when old dual-system contracts end; packaging sold from 1 January 2027 needs participation under the new law.
The Investor, 84 out of 100: You have the 2026 cliff on a calendar, and that is a better picture than most of my drawer."""

REQUIRED_MARKERS = (
    "LUCID Ledger.",
    "Price: $59 per shop",
    "58 out of 100 so far:",
    "I answered:",
    "84 out of 100:",
)


def check(text: str) -> list[str]:
    """Return every way the exchange would fail the competition gate."""
    problems = []
    if not 1 <= len(text) <= 1000:
        problems.append(f"length {len(text)} is outside 1..1000 characters")
    if not text.strip():
        problems.append("text is only white space")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            problems.append(f"missing required part: {marker!r}")
    if "http://" in text or "https://" in text or "www." in text:
        problems.append("text carries a link, which the brief forbids")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as error:  # pragma: no cover - defensive
        problems.append(f"text is not encodable as UTF-8: {error}")
    return problems


def main() -> int:
    problems = check(EXCHANGE)
    if problems:
        for problem in problems:
            print(f"entry check failed: {problem}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCHANGE + "\n")
    print(f"wrote {len(EXCHANGE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
