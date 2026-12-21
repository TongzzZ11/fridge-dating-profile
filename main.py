"""Your Fridge Writes Your Dating Profile — make.fun entry.

Writes one sentence, in the fridge's voice, to /output/entry.txt
(falling back to ./entry.txt when /output is not available).
"""

import os

ENTRY = (
    "Emotionally available 24/7, runs cold, hums when nervous: "
    "I've seen your 3 a.m. cheese era and the sauce from March, "
    "and I'm still here."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry must fit the gate"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
