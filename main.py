#!/usr/bin/env python3
"""The funniest one-line thing a laptop said before dying.

A single deterministic line: the laptop's last words, written to
/output/entry.txt when possible and always to ./output/entry.txt.
"""

import os
import stat

LINE = (
    "Tell my charger I loved it, tell Chrome I held its 94 tabs to the end, "
    "and tell autocorrect I knew exactly what you meant — every ducking time."
)


def write_entry(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


def main():
    for target in ("/output/entry.txt", os.path.join(".", "output", "entry.txt")):
        try:
            write_entry(target)
        except OSError:
            # A read-only or foreign-owned output dir must never crash us;
            # the other target still gets its copy.
            continue
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
