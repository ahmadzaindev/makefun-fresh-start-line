"""Advice for a Fresh Start — entry picker.

Goal: one sentence (<=120 chars incl. newline) someone starting over
can act on today. Scored on concrete same-day actions (clean corner,
honest list, small promise), warmth without cliché, and rhythm.
"""

import os

LIMIT = 120

CANDIDATES = [
    "Every journey begins with a single step, so believe in yourself and keep going.",
    "Start smaller than your pride wants: make the bed, answer one email, and let today be proof you can begin again.",
    "Begin with the ten-minute thing you are least embarrassed by; momentum is kinder than motivation.",
    "You don't need a new life today: one clean corner, one honest list, one small promise kept before dinner.",
]

SPECIFIC = ["bed", "email", "corner", "list", "promise", "dinner", "ten-minute"]
TRUE = ["today", "kept", "don't need a new life"]
BAD = ["journey", "believe in yourself", "single step"]


def score(text):
    # Same-day, doable actions beat motivational clichés.
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline in entry.txt
        points -= 1000
    points -= abs(len(text) - 100) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
