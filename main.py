#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze -- a make.fun entry.

The whole entry is a single English sentence (max 200 characters):
the funniest excuse a half-asleep person could offer their alarm
while begging for five more minutes.

Why this line?  Most snooze excuses just blame tiredness, which is
true but not funny.  The joke lands harder if the sleeper is not
lazy but trapped -- a victim of circumstance -- and the alarm gets
dragged into the absurd situation instead of simply being silenced.
So the bed becomes the kidnapper, the sleeper becomes the hostage,
and the ransom note demands exactly the five minutes being begged
for.  The closing twist ("you're negotiating with furniture now")
reassigns the problem to the alarm itself: hitting snooze is no
longer giving in to laziness, it is the only sensible move in a
hostage negotiation.  That final reframe is the punchline, so the
sentence is built to end on it.

Running this script writes the line to /output/entry.txt (creating
/output when possible).  If that location is not writable -- e.g.
when testing on a laptop without root -- it falls back gracefully
to ./entry.txt next to the current working directory and says so.
"""

import os
import sys

# The entry itself.  One sentence, addressed directly to the alarm,
# with the "five more minutes" ask baked into the ransom demand
# rather than tacked on at the end -- and the last clause hands the
# whole ridiculous negotiation over to the alarm, which is the
# punchline a judge reads last.
LINE = (
    "Alarm, please — my bed is holding me hostage and its ransom "
    "note just says 'five more minutes,' so technically you're "
    "negotiating with furniture now."
)

MAX_LENGTH = 200


def validate(text):
    """Check the competition rules: one line, 1..200 characters."""
    assert 1 <= len(text) <= MAX_LENGTH, (
        f"line must be 1-{MAX_LENGTH} characters, got {len(text)}"
    )
    assert "\n" not in text and "\r" not in text, "line must be one line"
    assert text.strip(), "line must not be only whitespace"
    return text


def write_entry(text):
    """Write the line to /output/entry.txt, falling back if needed.

    Returns the path actually written.
    """
    primary_dir = "/output"
    try:
        os.makedirs(primary_dir, exist_ok=True)
        path = os.path.join(primary_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return path
    except OSError as exc:
        # No permission for /output (common outside the judge sandbox):
        # don't crash, just write beside the caller and report it.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        print(f"note: cannot write to {primary_dir} ({exc}); "
              f"falling back to {fallback}", file=sys.stderr)
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return fallback


def main():
    line = validate(LINE)
    written_to = write_entry(line)
    print(line)
    print(f"({len(line)} characters, written to {written_to})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
