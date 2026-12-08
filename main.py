#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two sentence BTC call for tomorrow (Dec 9, 2026) to
/output/entry.txt, as the bounty gate requires: UTF-8 text, 1-400 chars.

The call is grounded in live market data checked at build time
(Dec 8, 2026, ~03:00 UTC, CoinGecko + CoinDesk):

- BTC traded at $46,869, after a brutal week: -23%, the steepest weekly
  slide since June 2022, with a low of $40,844 on Dec 5-6.
- The selloff was triggered Dec 2 by US security agencies warning about
  AI-discovered weaknesses in cryptography (a quantum-computing threat to
  wallet security), then eased Dec 5 when OpenAI and Anthropic said the
  weaknesses pose no immediate public threat.
- The bounce off the $40,844 low is already +17%, driven by short
  covering on deeply oversold conditions (14-day RSI below 20).
- The single catalyst inside the next 24 hours: the Federal Reserve
  decides on US interest rates on Wednesday Dec 9, with a quarter-point
  hike to 4.00%-4.25% overwhelmingly priced in (CME FedWatch).

Thesis: with the hike fully priced in, the decision removes the last
uncertainty hanging over the quantum-panic selloff, so the oversold
bounce extends toward the round $50,000 level. The call is dead if BTC
closes the day below $44,000 -- the level the bounce first reclaimed
on its way up from the low, so losing it means the bounce has failed.

The program runs in a sandbox with no network, so the call is embedded
here as a constant, not fetched at run time.
"""

import os
import re
import sys

# The call for tomorrow, Dec 9, 2026: direction, catalyst, invalidation.
CALL = (
    "Tomorrow BTC extends its oversold bounce toward $50,000 as the Fed's "
    "fully priced-in quarter-point hike clears the last uncertainty from "
    "the quantum-panic selloff. "
    "The call is dead if BTC closes the day below $44,000."
)


def check_call(text: str) -> list[str]:
    """Return a list of gate problems; empty means the call is valid."""
    problems = []
    if not 1 <= len(text) <= 400:
        problems.append(f"length {len(text)} outside 1-400 chars")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    if not 1 <= len(sentences) <= 2:
        problems.append(f"{len(sentences)} sentences, need 1-2")
    if "$" not in text or not re.search(r"\$\d[\d,]*", text):
        problems.append("no exact invalidation price level")
    if "tomorrow" not in text.lower():
        problems.append("does not name tomorrow")
    if "fed" not in text.lower():
        problems.append("no catalyst named")
    if not re.search(r"\b(toward|towards|to|above|below)\b", text.lower()):
        problems.append("no committed direction")
    return problems


def main() -> int:
    problems = check_call(CALL)
    if problems:
        print("CALL FAILED GATE:", "; ".join(problems), file=sys.stderr)
        return 1
    # The grader mounts /output; never remove that directory, just
    # create it if missing and write the entry file inside it. The
    # OUTPUT_DIR override exists only so the entry can be validated
    # locally without root-owned /output on the build machine.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {len(CALL)} chars to {out_path}")
    print(CALL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
