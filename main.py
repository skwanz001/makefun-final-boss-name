"""Entry for make.fun bounty "Name the Final Boss"
(u-shino-name-the-final-boss-bba81f6d).

The program writes one final-boss name -- and nothing else -- to
/output/entry.txt. The name is a single fixed string: deterministic,
no input, no network, standard library only.
"""

import os

# Why this name, in one breath: a choir is many voices at once, so it
# hints at scale; "hollow" says those voices sing nothing -- empty,
# dead, devouring -- which is menace without explaining itself. No
# "dark", "shadow", "void", "lord" or "king": none of the familiar
# fantasy parts the judge is told to discount. Spoken aloud it lands
# like a title card on the last encounter's screen, and it is short
# enough to repeat days later. That is the whole entry: the name alone.
BOSS_NAME = "The Hollow Choir"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
