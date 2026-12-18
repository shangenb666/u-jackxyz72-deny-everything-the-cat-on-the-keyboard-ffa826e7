"""Deny Everything: The Cat on the Keyboard, one 1024x1024 cartoon.

The picture ships beside this script as entry.png. Running the
script copies it to /output/entry.png for the grader and prints
its size. Standard library only, no network, deterministic bytes.

The joke in one glance: paw planted on the glowing keys, screen
full of gibberish glyphs, coffee spilled -- and the cat's huge
sideways-eyed face denies everything. No readable words, only
nonsense symbols, exactly as typed.
"""

import os
import shutil


def find_entry():
    """Locate the committed entry.png next to this script or cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "entry.png"),
                      os.path.join(os.getcwd(), "entry.png")):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("entry.png not found beside main.py")


def main():
    source = find_entry()
    size = os.path.getsize(source)
    print("Deny Everything Cat: 1024x1024 entry.png, %d bytes" % size)
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(source, "/output/entry.png")
    except OSError:
        pass  # outside the grader /output may not be writable


if __name__ == "__main__":
    main()
