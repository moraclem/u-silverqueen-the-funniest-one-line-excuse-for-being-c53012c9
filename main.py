"""Write one excuse for being late to the entry file.

Craft notes: the line opens like a real message someone sends while
running behind ("Sorry, I'm 10 minutes late"), then lands one concrete
domestic detail (a toddler, one hidden shoe) and a small warm twist in
the second half (the ransom was a banana). It stays believable enough
for a boss or friend to accept, carries a specific parent's voice
rather than a generic template, and reads in a single glance.
"""

import os

EXCUSE = (
    "Sorry, I'm 10 minutes late — my toddler hid one shoe, "
    "then charged me a banana to reveal where it was."
)


def write_entry() -> str:
    """Write the excuse to /output/entry.txt, with a local fallback."""
    if not 1 <= len(EXCUSE) <= 140 or not EXCUSE.strip():
        raise ValueError("excuse must be 1-140 non-whitespace characters")
    for directory in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(EXCUSE + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    path = write_entry()
    print(f"Wrote to {path}: {EXCUSE}")


if __name__ == "__main__":
    main()
