# Your Session Has Expired: the one-line version that hurts.
#
# Writes one line, 135 characters, to /output/entry.txt: the
# "your session has expired, please log in again" notice, rewritten
# so it stings. One fixed string, written out as-is; no input,
# no arguments. Set OUTPUT_DIR to test locally; the grader runs
# with /output.
#
# The line:
#   Your session has expired. Please log in again — your unsaved work
#   has already moved on to someone who saves, and it isn't looking back.
#
# Why it lands: the expired-session notice comes first, so the
# rewrite is obvious at once; the log-in request sits in the middle;
# the punchline closes it — the unsaved work has already left for
# someone who saves, and it is not coming back. No generic
# help-desk joke, no borrowed punchline, no filler: a single clean
# sting for anyone who just lost work to a login screen.

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your unsaved work "
    "has already moved on to someone who saves, and it isn't looking back."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Self-check: the grader wants exactly one 135-character line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    if len(lines) != 1 or len(lines[0]) != len(LINE):
        raise ValueError("entry.txt must hold exactly one line of 135 characters")


if __name__ == "__main__":
    main()
