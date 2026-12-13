"""Taste of Home: One Line, One Trick.

Writes a single home recipe line -- a named dish plus the one trick
that makes it taste like home -- to /output/entry.txt.

The line was written by hand for this bounty: mie ayam, with the trick
of ladling the broth over the noodles while it is still furiously
boiling, so the steam fogs the cook's glasses.

Self-contained: standard library only, no network, no secrets.
"""

import os

LINE = (
    "Mie ayam \u2014 ladle the chicken broth over the noodles while it\u2019s "
    "still furiously boiling, so the steam fogs my glasses and I eat the "
    "first bite blind, which is exactly how my mother serves it."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    text = LINE.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    # Read-back check: the file on disk must be exactly what we wrote.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt does not match the line")

    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    main()
