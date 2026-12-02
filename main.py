#!/usr/bin/env python3
"""Write the make.fun slogan entry to /output/entry.txt.

Competition: u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, not only
whitespace, one line. The slogan below is the entry: fixed text, written
verbatim every run, so the program is fully deterministic.

Self-check: main() verifies the slogan against the gate (1-140 characters,
a single line, not only whitespace) before writing anything, and aborts
with a clear message if the check fails, so a bad entry can never be
written out.
"""

import os

SLOGAN = "No resume. No interview. Just code \u2014 make.fun."


def main():
    # Gate self-check BEFORE writing: the entry must satisfy the
    # competition gate, otherwise fail loudly instead of writing bad output.
    if not 1 <= len(SLOGAN) <= 140:
        raise SystemExit(
            f"entry gate failed: slogan is {len(SLOGAN)} characters, "
            "must be 1-140 characters"
        )
    if "\n" in SLOGAN or "\r" in SLOGAN:
        raise SystemExit("entry gate failed: slogan must be a single line")
    if not SLOGAN.strip():
        raise SystemExit("entry gate failed: slogan must not be only whitespace")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the slogan bytes, no trailing newline: the gate counts
    # characters and the ranking tie-break counts bytes, so nothing extra.
    # Mode 0644 at creation, so the file is readable by the grader.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, SLOGAN.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
