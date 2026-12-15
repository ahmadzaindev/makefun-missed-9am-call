"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Brief order: (1) a one-line excuse for missing a 9 AM call,
(2) believable -- a real person could have lived it this
morning, (3) a fresh laugh inside the line, (4) tight, no
backstory, (5) no alarm clock, traffic or oversleeping.
Gate: 1-120 characters.
"""

import os

LIMIT = 120

CANDIDATES = [
    "Sorry I missed the 9 AM call -- my toddler hid my phone "
    "in the laundry basket and it rang from inside a towel.",
    "Sorry -- I was on a call at 8:59, just the wrong one, "
    "nodding confidently at strangers for six minutes.",
    "I missed 9 AM because my doorbell, dog, and delivery "
    "driver formed a union and all struck at 8:58.",
    "Sorry -- I joined at 9:00 with my mic muted, camera off, "
    "and apparently my whole presence muted too.",
    "My calendar said 9 AM, my brain read 9 PM, and somehow "
    "both of us felt extremely confident.",
]

# Clock detail makes it lived, not invented (criterion 2).
CLOCK = ("9 am", "8:59", "8:58", "9:00", "six minutes")
# A small humiliating scene beats a category (criterion 3).
SCENE = ("nodding", "strangers", "towel", "union", "muted",
         "confident")
STOCK = ("alarm", "traffic", "overslept", "slept in",
         "wifi", "internet went down")


def score(line):
    low = line.lower()
    total = 0
    total += 6 * min(2, sum(c in low for c in CLOCK))
    total += 5 * min(3, sum(s in low for s in SCENE))
    # Wrong-meeting confidence: believable and self-owning.
    total += 8 if "wrong one" in low and "nodding" in low else 0
    total -= 15 * sum(s in low for s in STOCK)
    total -= abs(len(line) - 105) // 12
    if len(line) + 1 > LIMIT:
        total -= 200
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    line = pick()
    assert 1 <= len(line) + 1 <= LIMIT
    assert "\n" not in line
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(line)


if __name__ == "__main__":
    main()
