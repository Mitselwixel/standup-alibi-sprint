#!/usr/bin/env python3
"""Standup Alibi Sprint entry for the make.fun $2 bounty.

Writes one funny excuse for missing the morning standup to
/output/entry.txt, deterministically. Python 3.13, standard library
only, no randomness, no network, no time.

The line: the neighbour's parrot learned to imitate the alarm, so
when it screamed "standup" at 9am the narrator assumed he was
dreaming and went back to sleep. The warning itself was the alarm —
and he slept through it anyway.
"""

import os

LINE = (
    "My neighbor's parrot learned to imitate my alarm, so when it "
    "screamed 'standup' at 9am I assumed I was dreaming and went "
    "back to sleep."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Validate the line against the scorer's gate BEFORE writing
    # anything: a bad line must fail fast and never reach disk as
    # /output/entry.txt. The gate is UTF-8 text of 1 to 200
    # characters, not only whitespace, a single line, no trailing
    # newline.
    body = LINE.strip()
    if not body or "\n" in body or not 1 <= len(body) <= 200:
        raise SystemExit("line failed the 1-line, 1-200 char gate")
    if LINE != LINE.rstrip("\n") or LINE.endswith("\n"):
        raise SystemExit("line must not end with a trailing newline")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # The grader collects outputs as another user: the file must stay
    # readable (mode 0644). A silent chmod failure would leave a 0600
    # file the grader cannot collect, so fail loudly instead of
    # swallowing the error.
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip verification: the bytes on disk must be exactly the
    # line we meant to ship.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        text = f.read()
    if text != LINE:
        raise SystemExit("entry.txt round-trip mismatch: disk content "
                         "differs from the entry line")
    print(f"wrote {OUTPUT_PATH} ({len(body)} chars)")


if __name__ == "__main__":
    main()
