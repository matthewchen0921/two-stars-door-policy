#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line — the honest review a cat would give its human —
(1-120 chars) to /output/entry.txt.
"""

import os

REVIEW = (
    "Two stars: the food is on time, but he locks the bedroom door at "
    "night, then blames me for the 3am zoomies."
)
# The review's shape: praise first (food service), then the verdict — the
# locked door causes the 3am zoomies the human then complains about.


def main():
    # Gate self-check: UTF-8 text, 1-120 chars, one line, not only whitespace.
    assert 1 <= len(REVIEW) <= 120, f"review is {len(REVIEW)} chars"
    assert "\n" not in REVIEW and REVIEW.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
