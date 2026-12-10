#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest - entry program.

Writes one single-line joke to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing): a joke about
the moment a phone dies at 1% battery.

Candidates weighed against the published judge brief, in its
order: (1) one single-line joke about a phone dying at 1%,
(2) an instantly recognisable moment - the last percent, the
pleading, the panic, (3) an unexpected turn, (4) warm and
self-recognising rather than mocking, and (5) tight wording
with no padding, landing in one breath. The description's own
examples (bargaining with the charger, the goodbye text typed
one letter per second) were used as the moment, not copied as
the punchline.

1. A goodbye-text line: at 1% the farewell gets so short it
   reads like a will. Tight, but the unfinished-text angle is
   the most crowded in a field this size.
2. A rituals line: dimming the screen, killing Bluetooth and
   closing every app, then negotiating like a hostage
   negotiator. Lived-in, yet the list pads the setup.
3. A commitment line: the phone leaves mid-sentence. Clean
   turn, though leaving-mid-sentence is a worn template.
4. A staying-in line: at 1% the phone and I agree neither of
   us is going out. Warm, but the panic never really arrives.
5. Chosen: the sprint and the plea. "Sprint for the charger"
   is the recognisable panic in four words, "stay with me"
   is the pleading everyone has actually whispered at a
   screen, and "like a movie medic" reframes both at the last
   moment - the phone is not a gadget failing, it is a
   patient being kept alive until help (the charger) arrives.
   The punch word lands last and nothing can be cut without
   losing the moment or the turn.
"""

import os
import sys

LINE = (
    "At 1%, I sprint for the charger whispering "
    "'stay with me' like a movie medic."
)


def validate(text):
    """Return a list of gate failures for text ([] means pass)."""
    problems = []
    if not text.strip():
        problems.append("blank or whitespace only")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if not 1 <= len(text) <= 140:
        problems.append("length %d outside 1-140" % len(text))
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if "  " in text:
        problems.append("double space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("control character")
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        print("gate failure: %s" % "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != LINE.encode("utf-8"):
        print("written bytes differ from chosen line", file=sys.stderr)
        return 1
    written = raw.decode("utf-8", errors="strict")
    problems = validate(written)
    if problems:
        print("gate failure on disk: %s" % "; ".join(problems),
              file=sys.stderr)
        return 1
    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
