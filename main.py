#!/usr/bin/env python3
"""Viral AI one-line joke entry for make.fun.

Writes one original one-line joke to entry.txt. Deterministic: the same
line on every run, no network, no randomness, no input read.

Output directory rule (the sandbox mounts the repository read-only, so the
program must never write next to itself): use MAKEFUN_OUTPUT_DIR when it is
set, else OUTPUT_DIR, else /output when that directory exists; only when
none of those apply (local validation) write beside this script.
"""

import os

JOKE = (
    # Punchline turns on the reversal: the human now works for the machine.
    "The AI promised to replace my job, so now I spend all day writing "
    "detailed instructions for the machine that was supposed to replace me."
)


def output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    text = JOKE
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
