"""One funny, warm note to stick on a bathroom mirror.

Candidates considered:
1. "Warning: the person in this mirror is loved, slightly late, and
   has toothpaste on their chin." Funny, but it reads like a sign
   anyone could print, not a note from one specific person.
2. "You snored like a tiny tractor, so I made tea. We're even."
   Warm and specific, though the mirror itself does no work in it.
3. "I liked you before coffee, which is basically a proposal."
   A good joke, but it could be stuck on a fridge just as easily.

The winner makes the sticky note itself the joke: it is physically
covering the worst of the morning hair, which only works on a mirror.
Then it turns warm ("gorgeous") and lands on a small act of care
(coffee already made), so the laugh and the affection arrive together
in one glance, the way a real partner would actually write it.
"""

import os


SETUP = "This note is strategically covering your bedhead. "
MIDDLE = "The rest of you? Gorgeous. "
ENDING = "Coffee's on, love."


def build_note():
    """Assemble the note: mirror joke, compliment, small act of care."""
    return (SETUP + MIDDLE + ENDING).strip()


def main():
    note = build_note()
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(note)
    except OSError:
        # Local runs may not be able to create /output; keep the same
        # single line beside the program instead.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(note)
    print(note)


if __name__ == "__main__":
    main()
