"""Entry program for the "It Works on My Machine" one-line excuse bounty.

The grader runs this file as ``python3 -P -s main.py`` with
MAKEFUN_OUTPUT_DIR pointing at a fresh directory. The program writes
the excuse line to ``entry.txt`` inside that directory, falling back
to ``./output`` when the variable is not set.
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

EXCUSE = (
    "My laptop had admin since 2023, the hackathon flag on, and "
    "Tuesday's build cached; the CEO's fresh browser at 09:15 had "
    "none of my three cheat codes \u2014 just a blank page."
)


def output_dir():
    """Return the directory the grader expects entry.txt in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return os.path.join(os.getcwd(), "output")


GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def check_gate(text):
    """Refuse to ship a line the sealed scorer would mark invalid.

    The gate wants UTF-8 text of 1 to 200 characters that is not
    only white space, so both bounds are asserted here, at write
    time, rather than trusted from the constant above.
    """
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d to %d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )


def main():
    check_gate(EXCUSE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
