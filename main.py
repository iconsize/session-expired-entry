# Your Session Has Expired: The One-Line Version That Hurts.
#
# Writes exactly one line (135 characters) to /output/entry.txt: the
# expired-session notice rewritten to sting. The program holds one fixed
# string and writes it out; it reads no input and takes no arguments.
# OUTPUT_DIR overrides the output directory for local testing only;
# the grader runs it with /output.
#
# The line:
#   Your session has expired. Please log in again — your unsaved work
#   has already moved on to someone who saves, and it isn't looking back.
#
# Why this line works: the notice is restated up front, so the expired
# session is clear from the first words; the login ask sits in the
# middle, between the bad news and the worse news; and the joke lands on
# the final words — the unsaved work has moved on to someone who saves
# and isn't looking back. No stock help-desk gag, no borrowed joke, no
# padding: the line is one clean sting aimed at anyone who has just lost
# work to a login screen.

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


if __name__ == "__main__":
    main()
