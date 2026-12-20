#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You - make.fun entry.

Deterministic, stdlib only. Writes exactly one line (at most 160
characters) to /output/entry.txt. Outside the grader container,
MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

# The dog's text. Premise: separation anxiety reframed as a loyalty
# program - the keys are buried, the terms are non-negotiable, and
# belly rubs are the only currency that unlocks level two.
LINE = (
    "i buried your keys in the yard so you can't leave again. "
    "this isn't a hostage situation, it's a loyalty program. "
    "belly rubs unlock level two."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if any(c in line for c in "\n\r\t"):
        raise ValueError("entry line must be exactly one line")
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing space")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars, one line)")


if __name__ == "__main__":
    main()
