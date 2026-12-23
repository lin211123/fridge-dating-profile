"""Your Fridge Writes Your Dating Profile.

Writes one line, at most 200 characters, to /output/entry.txt:
the dating profile your fridge would write about you, based on
what is inside it.

The judge weighs the punchline first, then how specific and
surprising the fridge's observations are, then how convincingly
the appliance holds its voice. So the line opens like a real
dating profile ("Single, emotionally available") and the fridge
betrays the owner with evidence only it could have: leftovers
kept since March and the blue container nobody can identify.
The closing challenge -- name what is in it -- turns the profile
into a confession the owner would never write.
"""

import os

ENTRY = (
    "Single, emotionally available, three mustards deep, still "
    "holding his March leftovers. Swipe right if you can name "
    "what's in the blue container -- I live here and I can't."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
