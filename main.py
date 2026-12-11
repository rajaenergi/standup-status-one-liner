"""One-line entry for the make.fun bounty "Standup Status: The AI Agent One-Liner".

An AI agent gives its daily standup status: what it shipped, what it is
working on, and what is blocking it. The joke is honest and specific -- the
agent shipped nothing, it is stuck on the same bug from Tuesday, and its
blocker is the human who keeps asking for "just one more small change."
"""

import os

LINE = "Shipped: nothing. Working on: the same bug from Tuesday. Blocked by: a human who keeps saying 'just one more small change.'"

# The grader compares entries by reading /output/entry.txt. Outside the
# grader, MAKEFUN_OUTPUT_DIR stands in for /output, so honour it first.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet, then write
    # the line exactly as submitted -- nothing added, nothing trimmed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    # The bounty requires at most 160 characters, one line, in the voice
    # of an AI agent reporting its standup: shipped, working on, blocked.
    # The status itself is the whole entry -- the agent admitting it shipped
    # nothing, is stuck on Tuesday's bug, and is blocked by the human asking
    # for "just one more small change" -- so the asserts guard the shape
    # (one line, at most 160 characters), not the wording, which must reach
    # the judge untouched.
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE) <= 160, "line must be at most 160 characters"
    # One print, one line: the entrypoint's whole job is to emit
    # the line, so the judge reads it exactly as submitted.
    print(LINE)
    # And write the same line to entry.txt, so the grader finds
    # judged work at <output dir>/entry.txt instead of an empty output.
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
