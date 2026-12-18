#!/usr/bin/env python3
"""Entry for: The Funniest Excuse for Missing a Meeting.

Format from the kit rules, checked before writing anything:
  * one English sentence, at most 20 words, sayable to a boss;
  * the program writes that line to /output/entry.txt;
  * the gate accepts UTF-8 text of 1 to 150 characters.
The judge weighs humor first, then originality, then natural delivery,
and explicitly punishes recycled stuck-in-traffic / dog-ate-it cliches.

Candidate angles considered and why they lost:
  1. Traffic, dead alarm, cat on the keyboard -- the three most obvious
     angles in a field of thousands; the brief names them as cliches.
  2. "I set three reminders, then attended the meeting in my head and
     minuted it" -- funny, but the joke is about daydreaming, and a boss
     hears "I chose not to come" underneath it.
  3. "I spent forty minutes nodding in the wrong meeting, approving
     someone else's budget like I owned a line item" -- a real recurring
     office pain and very sayable, but wrong-meeting is a crowded angle.
  4. A frozen video-call face watched for an hour -- specific, yet it
     needs the boss to picture a call the excuse never quite places.
  5. Waiting outside the wrong room, reframed by the room numbers
     themselves -- one concrete detail (4B versus 4D), arithmetic that
     checks out (B to D is exactly two letters), a full hour of earnest
     waiting that proves intent, and a punchline that reframes the whole
     mistake as being early. That is the line shipped below.

Delivery notes: it opens with the apology a real employee would say,
the semicolon keeps it one sentence, and the last four words are the
twist, so nothing after the punchline dilutes it.
"""

CANDIDATES = [
    "Sorry, I set three reminders, then attended the meeting in my head and minuted it.",
    "Sorry, I spent forty minutes nodding in the wrong meeting, approving someone else's budget like I owned a line item.",
    "Sorry, I waited outside Room 4B for an hour; you were in 4D, so I was two letters early.",
]

MAX_WORDS = 20
MAX_CHARS = 150


def check(line: str) -> str:
    """Hold the chosen line to every limit the rules state."""
    words = line.split()
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars, gate is {MAX_CHARS}"
    assert len(words) <= MAX_WORDS, f"{len(words)} words, limit is {MAX_WORDS}"
    assert line.endswith("."), "one sentence, ending in a full stop"
    assert line.count(".") == 1, "exactly one sentence"
    assert "\n" not in line, "one line only"
    return line


# The room-number line: earnest hour outside 4B, meeting in 4D, and the
# B-to-D gap reframed as arriving two letters early. Nineteen words,
# one sentence, and the punchline is the final four words.
ENTRY = check(CANDIDATES[2])


def main() -> None:
    """Write the excuse where the grader reads it.

    The sandbox provides /output; when running locally without it,
    fall back to ./output/entry.txt so the same program can be tested
    end to end before submission. The text is identical either way --
    no randomness, no clock, no input -- so both grader runs agree.
    """
    import os

    target = "/output/entry.txt"
    if not os.path.isdir("/output"):
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, {len(ENTRY.split())} words -> {target})")


if __name__ == "__main__":
    main()
