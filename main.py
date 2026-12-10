#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Entry for make.fun bounty u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47:
one line, the note a houseplant leaves for the person who forgot to water it.

The note: the plant has noticed the owner remembered the coffee, the keys
and the gym bag, while the soil has been dry since Tuesday -- and asks the
owner, politely, not to let the plant interrupt their routine. Polite on
the surface, cutting underneath: the three remembered things are the
owner's priorities, ranked against the plant, and the closing courtesy
("do not let me interrupt your routine") is the guilt trip itself. One
concrete piece of plant life (dry soil since Tuesday); the plant's own
weary voice; no explanation of the joke.

The program writes exactly that one note to /output/entry.txt. The gate
allows 1 to 200 characters, so the note is checked before it is written.
"""

import os

ENTRY = (
    "I see you remembered the coffee, the keys, and the gym bag \u2014 the "
    "soil has been dry since Tuesday, but please, do not let me interrupt "
    "your routine."
)

MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
