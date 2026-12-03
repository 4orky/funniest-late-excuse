#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged -- make.fun entry.

The program picks the best of fifteen hand-written one-sentence excuses for
arriving late to a meeting and writes it to /output/entry.txt. The line is
the whole entry: nothing is bought, nothing is fetched from the network.

How the winner is picked: fifteen excuses were written by hand against the
judge's brief, each one marked 0-10 on four counts -- how absurd the cause
of the lateness is, how cleanly the joke lands in one tight sentence with a
twist at the end, how fresh it feels (no stock traffic / broken alarm /
oversleeping, unless turned inside out), and how well it is worded with
concrete detail and a natural spoken rhythm. The marks are added up by
total_marks(); choose_winner() takes the highest total and, on a tie, the
shorter text, so the pick is the same on every run.

The top three, by total:
  1. swan (32/40) -- a swan steals a shoe and ransoms it for half a sandwich
  2. pigeon union (31/40) -- pigeons form a union and picket the driveway
  3. revolving-door mime (30/40) -- neither the mime nor I will admit who
     was pushing

Second pass (real revision): the winning draft read "a swan stole my shoe
and I had to negotiate its return in exchange for half my sandwich". It
scored top, but "negotiate its return in exchange for" is committee language
-- nobody blurts that out while apologising for being late. The revision
swaps it for "wouldn't give it back until I traded half my sandwich for
it": shorter, spoken, and the punch now lands on the last two words. The
revision is applied by apply_revision() as an exact, asserted string
replacement, so the draft in CANDIDATES and the shipped line cannot drift
apart silently.

The entry gate is 1-199 characters of non-whitespace UTF-8 text, one single
sentence; validate_entry() enforces it for every candidate before any pick
happens, and also rejects worn-out phrasing from FORBIDDEN.
"""

import sys
from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")
GATE_LIMIT = 199
FORBIDDEN = ("as an ai language model", "stuck in traffic", "my alarm didn't go off")

CANDIDATES = [
    {
        "name": "wedding bouquet",
        "text": "Sorry I'm late \u2014 my GPS rerouted me through a wedding, and I couldn't leave without catching the bouquet.",
        "marks": {"absurd": 6, "tight": 7, "fresh": 6, "wording": 7},
    },
    {
        "name": "goose grudge",
        "text": "Sorry I'm late \u2014 I stopped to help a goose cross the road, and it turns out geese hold grudges and follow you home.",
        "marks": {"absurd": 7, "tight": 6, "fresh": 7, "wording": 6},
    },
    {
        "name": "elevator magician",
        "text": "Sorry I'm late \u2014 my elevator got stuck between floors with a magician, and he made my phone disappear before the doors opened.",
        "marks": {"absurd": 7, "tight": 6, "fresh": 6, "wording": 6},
    },
    {
        "name": "film crew extra",
        "text": "Sorry I'm late \u2014 a film crew drafted me as an extra on the way here, and the director refused to let me leave the scene.",
        "marks": {"absurd": 6, "tight": 6, "fresh": 6, "wording": 6},
    },
    {
        "name": "swan",
        "text": "Sorry I'm late \u2014 a swan stole my shoe and I had to negotiate its return in exchange for half my sandwich.",
        "marks": {"absurd": 8, "tight": 8, "fresh": 8, "wording": 8},
    },
    {
        "name": "tow chain",
        "text": "Sorry I'm late \u2014 my car was towed by a tow truck that was itself being towed, so I just followed the chain.",
        "marks": {"absurd": 7, "tight": 7, "fresh": 7, "wording": 7},
    },
    {
        "name": "flash mob",
        "text": "Sorry I'm late \u2014 I got recruited into a flash mob halfway here, and legally I couldn't break formation.",
        "marks": {"absurd": 6, "tight": 7, "fresh": 6, "wording": 7},
    },
    {
        "name": "pigeon union",
        "text": "Sorry I'm late \u2014 the pigeons on my street formed a union and staged a picket line across my driveway.",
        "marks": {"absurd": 8, "tight": 7, "fresh": 9, "wording": 7},
    },
    {
        "name": "smart fridge hostage",
        "text": "Sorry I'm late \u2014 my own smart fridge held me hostage and refused to unlock the door until I admitted the milk was expired.",
        "marks": {"absurd": 7, "tight": 6, "fresh": 7, "wording": 6},
    },
    {
        "name": "hypnotized lamppost",
        "text": "Sorry I'm late \u2014 a street performer hypnotized me into believing I was a lamppost, and it took three joggers to snap me out of it.",
        "marks": {"absurd": 8, "tight": 6, "fresh": 8, "wording": 6},
    },
    {
        "name": "dog ate the car",
        "text": "Sorry I'm late \u2014 my dog ate my car keys, then my car, and honestly at that point I just walked here out of respect.",
        "marks": {"absurd": 7, "tight": 6, "fresh": 5, "wording": 7},
    },
    {
        "name": "revolving-door mime",
        "text": "Sorry I'm late \u2014 I got stuck in a revolving door with a mime, and neither of us would admit who was pushing.",
        "marks": {"absurd": 7, "tight": 8, "fresh": 7, "wording": 8},
    },
    {
        "name": "lift firefighter",
        "text": "Sorry I'm late \u2014 the lift broke down and I had to be rescued by a firefighter who insisted on debriefing me over coffee.",
        "marks": {"absurd": 5, "tight": 5, "fresh": 5, "wording": 6},
    },
    {
        "name": "mistaken celebrity",
        "text": "Sorry I'm late \u2014 I was mistaken for a celebrity at the station and spent forty minutes signing autographs for people I'd never met.",
        "marks": {"absurd": 6, "tight": 6, "fresh": 6, "wording": 7},
    },
    {
        "name": "alarm emancipation",
        "text": "Sorry I'm late \u2014 my alarm clock filed for emancipation, my phone joined the strike, and I woke up when the sun did.",
        "marks": {"absurd": 7, "tight": 6, "fresh": 7, "wording": 7},
    },
]

# Second pass: the winner's draft, and the exact revised line that ships.
REVISION_OLD = "I had to negotiate its return in exchange for half my sandwich."
REVISION_NEW = "wouldn't give it back until I traded half my sandwich for it."


def total_marks(candidate):
    return sum(candidate["marks"].values())


def validate_entry(text):
    """Gate: 1-199 chars, not only whitespace, exactly one sentence."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > GATE_LIMIT:
        raise ValueError(f"entry is {len(text)} characters, over the {GATE_LIMIT} limit")
    lowered = text.lower()
    for phrase in FORBIDDEN:
        if phrase in lowered:
            raise ValueError(f"entry uses worn-out phrasing: {phrase!r}")
    body = text.strip()
    if not body.endswith("."):
        raise ValueError("entry must end with a full stop (one sentence)")
    inner = body[:-1]
    if any(ch in inner for ch in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in body:
        raise ValueError("entry must be a single line")
    return True


def choose_winner():
    for candidate in CANDIDATES:
        validate_entry(candidate["text"])
    return max(CANDIDATES, key=lambda c: (total_marks(c), -len(c["text"])))


def apply_revision(text):
    """Second-pass revision of the winning draft; exact and asserted.

    The revision must change the draft (a no-op replacement is a bug, not
    a revision) and must not lengthen the line: the whole point of this
    pass was to cut committee wording for spoken wording.
    """
    if REVISION_OLD not in text:
        raise ValueError("revision anchor not found in winning draft")
    revised = text.replace(REVISION_OLD, REVISION_NEW, 1)
    if revised == text:
        raise ValueError("revision left the winning draft unchanged")
    if len(revised) > len(text):
        raise ValueError("revision made the winning line longer")
    validate_entry(revised)
    return revised


def main():
    winner = choose_winner()
    entry = apply_revision(winner["text"])
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(entry, encoding="utf-8")
    print(f"winner: {winner['name']} ({total_marks(winner)}/40, {len(entry)} chars)")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
