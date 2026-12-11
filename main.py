#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter (<=700 chars) to a friend who has just made
their first crypto mistake: one honest lesson, real encouragement.
"""
from pathlib import Path

ENTRY = "Hey. I heard about the trade, and I know that knot in your stomach — I've sat with that exact feeling, staring at a balance that used to be bigger. Here's the one thing I wish someone had told me then: the money is tuition, not a verdict. Everyone who stays in this space pays it once, and the ones who last are just the ones who kept the receipt. So write it down while it's fresh — what you believed, what you missed — and keep that note where you'll see it. Next time you'll hear your own voice before you click. I'm glad you told me. We'll laugh about this one day. I promise."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
