#!/usr/bin/env python3
"""One sentence that fixes coding agents.

A system prompt line that closes the broken verification loop: an agent
must not declare a task done without running the project's own tests
and quoting the result, and must say so if a test cannot run instead of
claiming success. The program prints the sentence and, when the
grader's output directory exists, writes it to entry.txt there. Python
standard library only; nothing is read from anywhere, so every run is
identical.
"""

import os
import sys

SENTENCE = (
    "Never call a task done until you have run the project's own tests "
    "and quoted the result; if a test cannot run, say so instead of "
    "claiming success."
)

# The gate accepts 1 to 200 characters; stay well inside it.
if not 1 <= len(SENTENCE) <= 200:
    sys.exit("sentence is outside the 1-200 character gate")

# The entry must be exactly one sentence: refuse an embedded newline.
if "\n" in SENTENCE:
    sys.exit("sentence must be a single line")

# One sentence means one sentence: no leading/trailing whitespace, and
# it ends with a full stop, so the judge reads a complete instruction.
if SENTENCE != SENTENCE.strip() or not SENTENCE.endswith("."):
    sys.exit("sentence must be a single trimmed sentence ending with a full stop")


def main() -> None:
    sys.stdout.write(SENTENCE + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(out_dir):
        entry_path = os.path.join(out_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(SENTENCE)
        # The grader reads /output as another user, so the file must be
        # readable by anyone, whatever the local umask is.
        os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
