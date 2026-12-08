"""One Line, Anyone: Advice for a Fresh Start.

One sentence, at most 120 characters: advice for someone starting over that they could act on that day. The program weighs candidates the way the brief does: actionable advice first, then warmth, then a specific insight, then freshness and rhythm.
"""

import os

LIMIT = 120

CANDIDATES = ['Every journey begins with a single step, so believe in yourself and keep going.', 'Start smaller than your pride wants: make the bed, answer one email, and let today be proof you can begin again.', 'Begin with the ten-minute thing you are least embarrassed by; momentum is kinder than motivation.', "You don't need a new life today: one clean corner, one honest list, one small promise kept before dinner."]

# Concrete details the brief rewards, not moods.
SPECIFIC = ['bed', 'email', 'corner', 'list', 'promise', 'dinner', 'ten-minute']
# Signals the line really closes the loop / lands the twist.
TRUE = ['today', 'kept', "don't need a new life"]
# Generic filler the brief punishes.
BAD = ['journey', 'believe in yourself', 'single step']


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) > LIMIT:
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
