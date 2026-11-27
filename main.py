#!/usr/bin/env python3
"""Sick-day excuse entry for make.fun.

Writes one line -- the funniest sick-day excuse we could land in a
single breath -- to /output/entry.txt, and nothing else.
"""

import os

ENTRY = (
    "Sorry, can't come in \u2014 my antivirus ran a scan overnight "
    "and quarantined me. Apparently I'm the malware now."
)

# The sealed gate only accepts 1-200 characters; refuse to write an
# entry that could never be judged instead of shipping it silently.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # The grader collects the output as another user, so the file must
    # be world-readable. Only the file gets its mode set, never the
    # /output directory itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
