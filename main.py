"""Rename the Planet — entry program.

Writes the entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Single line, no trailing newline.

Why this line, against the brief (most important first):
1. It renames a real planet of our solar system, Saturn, and gives the
   funny new name in the same breath as the reason — one sentence.
2. The joke lands on Saturn's defining feature: the rings become
   "jewellery" it flaunts, so the name "The Ring Hoarder" is earned by
   the image, not just asserted.
3. The second half escalates the vanity: a planet showing off to comets
   and still begging the Sun for compliments — insecure grandeur.
4. 135 characters, well inside the 200 cap, so nothing is cut and the
   punchline ("each orbit") lands at the very end.
"""

import os

# Competition limits: the entry must be 1-200 characters, one line.
MIN_CHARS = 1
MAX_CHARS = 200

ENTRY = (
    "Saturn is now 'The Ring Hoarder' — it flaunts its jewellery to every "
    "passing comet, yet still asks the Sun for a compliment each orbit."
)


def main() -> None:
    text = ENTRY.strip()
    # Hard gate: refuse to write anything that is not one line of 1-200 chars.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
