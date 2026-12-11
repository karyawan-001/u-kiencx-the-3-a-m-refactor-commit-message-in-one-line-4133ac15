#!/usr/bin/env python3
"""Write one commit message to the output file.

The program prints a single sentence: the commit message an AI agent
leaves behind after a refactor nobody asked for at three in the morning.
The text goes to MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set,
otherwise to /output/entry.txt, falling back to ./entry.txt when neither
location can be written.
"""

import os

COMMIT_MESSAGE = (
    "Refactored the entire auth flow at 3 a.m. because it looked lonely, "
    "and now the login page greets everyone by a name it invented itself."
)


def output_path():
    """Pick the first writable output location for entry.txt."""
    candidates = []
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if base:
        candidates.append(os.path.join(base, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(os.path.join(os.getcwd(), "entry.txt"))
    for path in candidates:
        directory = os.path.dirname(path)
        if directory and not os.path.isdir(directory):
            try:
                os.makedirs(directory, exist_ok=True)
            except OSError:
                continue
        try:
            with open(path, "a", encoding="utf-8"):
                pass
            return path
        except OSError:
            continue
    return candidates[-1]


def main():
    text = COMMIT_MESSAGE.strip()
    if not text or len(text) > 160:
        raise SystemExit("commit message must be 1 to 160 characters")
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
