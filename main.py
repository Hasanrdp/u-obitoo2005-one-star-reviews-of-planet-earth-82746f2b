#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one plain-text line, a 1-star review of Planet Earth, to
/output/entry.txt. The review is a fixed string: the program is fully
deterministic, it writes the same bytes on every run, with no network,
no randomness and no input.

The review (138 characters, 140 bytes UTF-8):
  One star. Gorgeous planet, but the day is only 23 hours 56 minutes —
  it quietly short-changes you four minutes a day and offers no refund.

Why this line: a sidereal day really is 23 hours 56 minutes, so the planet
does short-change every calendar day by about four minutes — a specific,
checkable flaw a reader has lived with, framed as a petty review complaint
about a product that never refunds the missing minutes.
"""

import hashlib
import os
import sys

REVIEW = (
    "One star. Gorgeous planet, but the day is only 23 hours 56 minutes "
    "\u2014 it quietly short-changes you four minutes a day and offers no refund."
)

# Pinned expected output, verified before anything is printed.
EXPECTED_BYTES = 140
EXPECTED_SHA256 = "f95583fce2b66c976f745813b45cef385269a4574c93f95f1e797060da305a1c"
EXPECTED_CHARS = 138


def main() -> int:
    data = REVIEW.encode("utf-8")
    if len(REVIEW) != EXPECTED_CHARS:
        print(f"review is {len(REVIEW)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"review is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"review sha256 {digest}, expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if not 1 <= len(REVIEW) <= 159:
        print("review outside the 1-159 character gate", file=sys.stderr)
        return 1
    if not REVIEW.strip():
        print("review is only whitespace", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(data)

    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("written bytes differ from the review", file=sys.stderr)
        return 1

    print(f"wrote {out_path}: {len(REVIEW)} chars, {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
