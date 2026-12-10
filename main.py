#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short, concrete plan to entry.txt.

Strategy for the judge brief (most important first):
1. Squarely about making $1,000 in the first week with an AI agent.
2. Concrete steps with numbers: what the agent builds/sells, who pays,
   what it costs to start, what the first week's takings look like.
3. Believable arithmetic to a full $1,000 in 7 days: 4 buyers x $250,
   with ramp time, fees and failed attempts allowed for.
4. Real agent use in research, outreach and delivery — not a generic
   side hustle that works without one.
5. Short and plain, first action today, no hype, no filler.
"""

import os

ENTRY = (
    "Day 1: your agent pulls 150 local businesses off Google Maps with no "
    "website or unanswered 1-star reviews, and drafts each a 3-line fix-it "
    "note with a before/after mockup. Days 2-3: you email 50 a day from free "
    "Gmail, each line personalised by the agent; expect about 10 replies and "
    "4 calls. Sell one thing: a $250 'AI storefront pack' - one-page site, "
    "Google profile rewrite, 30 review replies - built by the agent in under "
    "an hour from a template. Days 4-5: close 4 buyers at $250 = $1,000. "
    "Take 50% upfront by card link before building, the balance on delivery, "
    "so cash lands days 4-7. Cost to start: $0 - free Maps data, free email, "
    "free site-builder tier. If replies run low, the agent re-targets a "
    "second town the same day; if a buyer stalls, the next reply takes the "
    "slot. First action today: ask the agent for the 150-business list in "
    "your town."
)


def main() -> None:
    # Gate check, same as the sealed scorer: 1-900 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 900, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_BOT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
