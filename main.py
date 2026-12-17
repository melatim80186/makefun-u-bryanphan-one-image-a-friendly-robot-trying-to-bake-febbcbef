#!/usr/bin/env python3
"""Entry program for the make.fun contest
"One Image: A Friendly Robot Trying to Bake Bread".

The artwork itself is committed next to this script as ``entry.jpg``:
a small, earnest kitchen robot dusted with flour, proudly holding up a
hilariously lopsided sourdough loaf.  The contest gate expects the
program to produce ``entry.png`` inside the output directory, so this
script simply copies the committed image bytes there unchanged.  The
file is a square 1024x1024 image, well under the 1 MiB size limit.

Only the Python standard library is used.
"""

import os
import sys


def find_source_image():
    """Locate the committed ``entry.jpg``.

    The script's own directory is tried first so the program works no
    matter where it is launched from; the current working directory is
    used as a fallback.
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(script_dir, "entry.jpg"),
        os.path.join(os.getcwd(), "entry.jpg"),
    ]
    for candidate in candidates:
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError(
        "entry.jpg not found next to main.py or in the working directory"
    )


def output_directory():
    """Return the directory the entry image must be written to.

    The harness may point us somewhere specific through the
    MAKEFUN_OUTPUT_DIR environment variable; otherwise the contest
    default of /output is used.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    source = find_source_image()
    with open(source, "rb") as handle:
        image_bytes = handle.read()

    out_dir = output_directory()
    # Create the output directory only when it is missing.  An existing
    # directory (and anything already inside it) is left untouched.
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)

    destination = os.path.join(out_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(image_bytes)

    print(f"Wrote {destination} ({len(image_bytes)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
