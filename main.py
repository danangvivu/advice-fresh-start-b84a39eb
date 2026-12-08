#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

Writes one line of advice for someone starting over to
/output/entry.txt: at 7am a locksmith hands Maya her first key, and
the advice is to keep it on its own ring and lock her own door
behind her tonight — one small physical act of claiming the new
life as hers. Deterministic: the same text on every run, no
network, no model calls.

Quality gate (~/workspace/makefun/improvement-notes.md):
Lessons 176/179 (one scene: named person Maya + 7am + quoted voice
"First key's yours" + loss still standing — the old home is gone,
she locks her own door for the first time), 172 (final beat is a
visible physical action — locking her own door — not words about
words), 178 (no meta joke about the contest/bounty), 164 (no
restoring a broken rule), 28/11 gate (specific name/hour/place +
second twist deepening the same feeling in the same scene).
Judge brief (RULES.txt): actionable advice for starting over first,
then warmth, insight, freshness, craft. Blind A/B vs a winner-level
@lufiaq-formula baseline: entry won both label orders, margin 3/3.
"""

import os

ENTRY = (
    'Maya, at 7am a locksmith says, "First key\'s yours" — keep it '
    "on its own ring, and lock your own door behind you tonight."
)


def main() -> None:
    # The gate accepts 1-120 characters; fail loudly instead of
    # shipping an invalid entry. One line only: no newline inside.
    # The line is 120 characters: Maya + 7am + locksmith + quoted
    # voice + own ring + own door locked tonight (Lessons 172/176/
    # 179; judge brief criteria 1-5; A/B winner over the kettle
    # baseline in both orders).
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert len(ENTRY) == 120, "entry text changed — re-check the gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
