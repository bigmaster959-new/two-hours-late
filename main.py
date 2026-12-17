"""Two hours late, one perfect excuse.

The message is built in three beats a flustered worker would
actually send: an apology to the boss that admits the oversleep,
the ridiculous dream-meeting excuse, and a short promise that
the real person is already on the move.
"""

from pathlib import Path

# Beat one: name the boss first, then admit the full two hours.
# Owning it up front is what makes the absurd excuse that
# follows sound like panic rather than a prepared performance.
APOLOGY = "Sorry boss, woke two hours late"

# Beat two: the excuse itself. In the dream the sender was not
# merely awake but exemplary: present at the meeting, following
# along, and taking notes good enough to brag about. That
# diligence is the joke, and it explains the deep sleep.
DREAM_MEETING = "in my dream I'd already attended the meeting"
DREAM_NOTES = "and taken excellent notes"

# Beat three: stop explaining and start moving. A boss reading
# this wants shoes on pavement, not a fourth sentence of lore.
PROMISE = "Sprinting in now."


def apology_beat():
    """Open with the apology and the size of the oversleep."""
    return f"{APOLOGY} —"


def excuse_beat():
    """Explain that the dream shift felt completely real."""
    return f"{DREAM_MEETING} {DREAM_NOTES}."


def promise_beat():
    """Close by moving, because the boss wants a person, not prose."""
    return PROMISE


def assemble_entry():
    """Join apology, excuse and promise into one text message.

    The order matters: apology first so it reads as a message
    to a boss, excuse second while the panic is fresh, and the
    promise last so the final image is someone running.
    """
    beats = [apology_beat(), excuse_beat(), promise_beat()]
    for beat in beats:
        if not beat.strip():
            raise ValueError("a beat came out empty")
    return " ".join(beats)


def check_entry(text):
    """Refuse anything outside the gate, the cap, or one line.

    The gate allows 1 to 180 characters and the brief asks for
    under 25 words, so both limits are checked here rather
    than trusted. Clean single spacing keeps it looking like
    a text a person typed in a hurry, not padded output.
    """
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-180")
    if len(text.split()) > 24:
        raise ValueError("entry must stay under 25 words")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
