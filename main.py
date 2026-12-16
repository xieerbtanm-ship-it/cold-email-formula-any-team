#!/usr/bin/env python3
"""Write the cold email formula entry to entry.txt in the output directory.

The output directory defaults to /output and can be overridden with the
MAKEFUN_OUTPUT_DIR environment variable for local testing. The entry text
is validated to be between 1 and 1000 characters before anything is written.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = """SUBJECTS (pick one):
1. [Company] + [trigger]: one idea
2. How [peer company] cut [pain metric] by [X]%
3. [First name], worth a look?
4. Quick question on [process]

EMAIL:
Hi [First name] — saw [trigger: launch / new hire / post] at [Company]. When [peer company] hit that stage, [pain] was costing them [metric]; with [product] they [result] in [timeframe], without [usual trade-off].
If [pain] is on your list, I'll show the exact setup they used and what it would look like at [Company] — no pitch deck, just the workflow and the numbers.
Open to 15 minutes [Tue or Wed]? Or reply "send" and I'll share the 2-minute teardown first.

FOLLOW-UP (day 3):
Hi [First name], floating this up: want the teardown, a 15-minute look, or should I close the loop? Any answer helps. — [Your name]

FILL ONCE: trigger = one true, recent fact; peer = a company like theirs; pain/metric/result = one verifiable number, never a vague claim.
"""


def main() -> int:
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        print(
            f"error: entry is {len(ENTRY_TEXT)} characters; "
            "the bounty requires between 1 and 1000 characters",
            file=sys.stderr,
        )
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"wrote {len(ENTRY_TEXT)} characters to {output_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
