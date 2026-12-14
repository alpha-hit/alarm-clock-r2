#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Round 2 polish. Round 1 ("I Chose Mercy", a calendar of dread
appointments) ranked 1928/4503, so the alarm-as-character voice
worked but needs more specific alarm detail and a sharper final
twist. This version keeps the clock as a character with agency,
adds exact ringing times, and ends on a three-beat punchline
instead of a single soft word.

WIN METHOD - three original candidates drafted in-session:

A. "Your 6:30 alarm was ready, but your 2:14 a.m. search - 'can
   humans hibernate?' - showed real commitment, so I respected
   the research."
   Rejected: fresh and specific, but the clock barely acts; it
   reads as a phone/search joke wearing an alarm costume, and
   "respected the research" is a gentle closer, not a twist.

B. "I rang at 7:00, 7:09, and 7:18; you begged like a hostage
   negotiator, so at 7:27 I accepted your terms - no witnesses,
   no work, no pants."
   CHOSEN: four exact times make the escalation concrete and
   alarm-specific (nine-minute snooze intervals a judge can
   picture), the hostage-negotiator frame is an angle the
   snooze/battery/thrown-clock crowd will not have, the clock
   stays in character as the party who finally surrenders, and
   the closing triplet drops from crime to job to pants - the
   last word is the twist and it is quotable.

C. "At 6:58 you whispered 'please, not today' at the ceiling,
   so I filed it as your resignation and let Monday promote
   itself."
   Rejected: the resignation paperwork angle is neat, but the
   clock never rings, the joke needs a second read to parse
   who resigned from what, and "Monday promote itself" is
   abstract next to a concrete final image.
"""

import hashlib
import os
import sys

# The negotiation, beat by beat: three rings at nine-minute
# intervals, the begging, the surrender at 7:27, then the terms.
RINGS = ("7:00", "7:09", "7:18")
SURRENDER = "7:27"
TERMS = ("no witnesses", "no work", "no pants")

LINE = (
    "I rang at 7:00, 7:09, and 7:18; you begged like a hostage "
    "negotiator, so at 7:27 I accepted your terms \u2014 no "
    "witnesses, no work, no pants."
)


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Pinned shape of the chosen line, so any accidental edit
    # fails loudly instead of shipping quietly.
    if len(line) != 137 or len(line.split()) != 27:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "8f3b18887e879901b53b78689f886e6d423d45c9ea351bb6dbf12464f2a8dcf6":
        raise ValueError("pinned digest changed")
    beats = RINGS + ("hostage negotiator", SURRENDER,
                     "I accepted your terms") + TERMS
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(beat) for beat in beats]
    if order != sorted(order):
        raise ValueError("beats out of order")
    # The nine-minute intervals are the concrete detail; verify
    # the arithmetic instead of trusting the typed times.
    def minutes(clock):
        hours, mins = clock.split(":")
        return int(hours) * 60 + int(mins)
    stamps = [minutes(t) for t in RINGS + (SURRENDER,)]
    gaps = [b - a for a, b in zip(stamps, stamps[1:])]
    if gaps != [9, 9, 9]:
        raise ValueError("ring intervals must be nine minutes")
    lowered = line.lower()
    for stale in ("mercy", "snooze", "battery", "batteries",
                  "threw me", "calendar", "dentist", "leg day",
                  "five more minutes", "clocked out"):
        if stale in lowered:
            raise ValueError("stale or round-1 phrase: " + stale)


def main():
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    # Read back what the judge will read and verify it byte for
    # byte, so a truncated or mangled write cannot ship.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise ValueError("entry.txt read-back mismatch")
    if written.decode("utf-8").strip() != LINE:
        raise ValueError("entry.txt content mismatch")
    print(LINE)
    print(f"{len(LINE)} chars, {len(LINE.split())} words -> {path}")


if __name__ == "__main__":
    sys.exit(main())
