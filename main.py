#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — variant A.

Writes a single roast line about the TODO/FIXME graveyard and git blame
to /output/entry.txt (and a repo-root copy of entry.txt, best effort).
Deterministic: the same line every run.
"""

import os

ROAST = (
    "git blame says the TODO you just opened was written by an engineer "
    "who left in 2019, so the only person who understands this code is "
    "a ghost with no Slack account."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ROAST)
    except OSError:
        pass


if __name__ == "__main__":
    main()
