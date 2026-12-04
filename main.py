"""Entry for make.fun bounty: Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story (max 1000 characters) to /output/entry.txt.
The story is written in English; both languages are weighed the same by the judge.
"""

import os

STORY = (
    "Every evening at six, Ada sets her stall on the pier and sells sunsets. "
    "Not photographs \u2014 she traps the light in jam jars, each labelled in "
    "her neat hand: Tuesday, pink, with gulls. Night-shift workers buy them "
    "and unscrew the lids at 3 a.m., when the dark is heaviest.\n"
    "\n"
    "One jar she never sells. It holds the evening her husband proposed: "
    "orange, shaking, the sea on fire.\n"
    "\n"
    "Tonight a boy counts out every coin he owns and points at it. "
    "\u201cFor my mum,\u201d he says. \u201cShe works nights at the cannery. "
    "She\u2019s never seen one.\u201d\n"
    "\n"
    "Ada looks at the coins, at the boy, at the jar. Then she laughs \u2014 "
    "a sound she hasn\u2019t made in years \u2014 and points past his shoulder.\n"
    "\n"
    "The real sun is setting right now, spilling gold across the harbour, "
    "and she has missed it every evening for a decade, busy selling copies "
    "of it.\n"
    "\n"
    "She presses the jar into his hands anyway. \u201cOpen it where she can "
    "see it,\u201d she says. \u201cAnd tell her the real one comes free.\u201d"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"Wrote {len(STORY)} characters to {path}")


if __name__ == "__main__":
    main()
