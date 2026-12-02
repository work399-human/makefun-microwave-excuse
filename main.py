#!/usr/bin/env python3
"""make.fun entry: The Microwave's Best Excuse.

Pure Python 3 standard library. No input, no network, no randomness.
Writes one line -- the excuse a microwave gives when it has stopped
heating the food but keeps spinning -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line must pass the competition gate: UTF-8 text, 1 to 280
characters, not only whitespace, a single line spoken by the
appliance itself, in its own voice.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Draft lines, written in this session. Each is one line spoken by the
# microwave itself, first person, deadpan, in its own voice. The
# program picks the best one below.
CANDIDATES = [
    # v1: the heating was always a favour; the spin is the real job.
    "The plate still spins because spinning is my job; the heating part was always a favour, and I've stopped doing favours.",
    # v2: the microwave reframes itself as a plate spinner, blames the oven.
    "Look, the turntable turns, the light's on, the beep works -- if you wanted hot food you should have asked the oven, I'm just a very loud plate spinner.",
    # v3: three years without a thank you, so today is a strike.
    "I heated your leftovers for three years without a single thank you, so today the plate spins and the food stays cold -- call it a strike.",
    # v4: the magnetron called in sick; the turntable never misses a shift.
    "The magnetron called in sick, but the turntable never misses a shift -- enjoy your cold soup, freshly rotated.",
    # v5: heating is a different department, and they're on lunch.
    "I'm not broken, I'm on a break: the plate still turns because turning is easy, heating is a whole different department and they're on lunch.",
    # v6: two minutes spent admiring the spin; the plate is mesmerising.
    "Your food is cold because I spent the whole two minutes admiring how well the plate spins -- honestly, watch it, it's mesmerising.",
    # v7: spinning is cardio, heating was the day job, and the day job is quit.
    "Spinning is my cardio, heating was my day job, and I quit the day job -- the plate, however, is still going strong.",
    # v8: the microwave did heat, but only the plate -- a literal reading.
    "I did heat something: the plate. The food was standing on it the whole time and never once asked to be included.",
]

MAX_CHARS = 280

# Scoring rubric, in the judge brief's own order (max 15):
#   on-topic excuse from the microwave, one-liner ......... 0-3
#   surprise / twist on first read ........................ 0-3
#   one specific detail, not a generic tired complaint .... 0-3
#   a single sentence, no second sentence / hashtag ....... 0-2
#   appliance's own voice (first person, sounds like it) .. 0-2
#   kitchen-friendly, repeatable out loud ................. 0-2
# Stock phrasing to avoid: generic "I'm tired", "I'm broken",
# "I need a rest" -- the brief says a specific detail beats a
# generic complaint about being tired.
SCORES = {
    "v1": [3, 2, 2, 2, 2, 2],   # 13
    "v2": [3, 3, 2, 1, 2, 2],   # 13 -- two sentences, loses a point
    "v3": [3, 3, 3, 2, 2, 2],   # 15
    "v4": [3, 3, 3, 1, 2, 2],   # 14 -- two sentences, loses a point
    "v5": [3, 2, 3, 1, 2, 2],   # 13 -- two sentences, loses a point
    "v6": [3, 2, 2, 1, 2, 2],   # 12 -- two sentences, loses a point
    "v7": [3, 2, 2, 2, 2, 2],   # 13
    "v8": [3, 3, 2, 1, 2, 2],   # 13 -- two sentences, loses a point
}

# v3 wins outright (15): on-topic, surprise strike twist, the specific
# "three years without a single thank you" detail, one sentence,
# first-person appliance voice, clean and repeatable. No candidate
# beats it on any criterion, so no tie-break is needed.
BEST = "v3"


def pick():
    """Return (version, line) of the winning candidate."""
    ranked = sorted(
        SCORES.items(), key=lambda kv: sum(kv[1]), reverse=True
    )
    top = ranked[0][0]
    assert top == BEST, f"rubric winner {top} != expected {BEST}"
    idx = int(top[1:]) - 1
    return top, CANDIDATES[idx]


def gate(line):
    """The competition gate: UTF-8, 1-280 chars, not only whitespace,
    a single line."""
    if not line or not line.strip():
        return False
    if len(line) > MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")
    return True


def main():
    version, line = pick()
    assert gate(line), f"gate failed for {version}: {line!r}"
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)  # no trailing newline: the gate counts characters
    print(f"{version}: {len(line)} chars -> {path}")


if __name__ == "__main__":
    main()
