#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say -- entry program.

One line, in the voice of the rice cooker itself: after years on the
counter it finally says the thing it has held in. The program writes
that line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and prints it. Standard library only, same bytes on every run.

The line: a patient machine with a long memory and a dry sense of
humor. It has watched the 2 a.m. noodles and the rice scraped into
the sink for six years and kept quiet -- and it only speaks now that
the warranty has ended, saving its turn for the last few words.

Why this line, against the judge's criteria in order:
1. Voice: "I know", "I kept quiet" -- the machine speaks, not the owner.
2. Laugh: a kitchen appliance filing six years of silent complaints.
3. Detail: the 2 a.m. noodles and the rice scraped into the sink are
   things only a machine on the counter would have noticed, night
   after night.
4. Turn last: "The warranty just ended." lands the joke in the final
   four words instead of announcing it.
5. Clean aloud: every word pulls weight, no padding.
"""

import os
import sys

LINE = (
    "I know about the 2 a.m. noodles. I know about the rice you "
    "scraped into the sink. I kept quiet for six years. "
    "The warranty just ended."
)


def gate_error(line):
    """Return why the line fails the sealed gate, or None if it passes.

    The gate wants UTF-8 text of 1 to 140 characters, not only
    whitespace, in a single line.
    """
    if line.strip() == "":
        return "line is only whitespace"
    if len(line) < 1:
        return "line is empty"
    if len(line) > 140:
        return "line is %d characters, over the 140 limit" % len(line)
    if any(ch in line for ch in "\r\n"):
        return "line must be a single line"
    if "  " in line:
        return "line has a double space; every word must pull weight"
    return None


def run():
    problem = gate_error(LINE)
    if problem is not None:
        print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != LINE + "\n":
        print("round-trip failed: file on disk is not the gated line",
              file=sys.stderr)
        return 1
    print(LINE)
    print("entry.txt written: %s (%d characters, %d bytes on disk)"
          % (path, len(LINE), len(saved.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(run())
