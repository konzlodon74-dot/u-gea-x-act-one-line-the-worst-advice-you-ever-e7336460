"""One Line: The Worst Advice You Ever Actually Followed."""

import os

# The whole entry: one line, worst advice followed, and what it cost.
LINE = (
    "'Just be yourself,' they said, so I was, at the job interview. "
    "Cost me the job, but saved us both a very awkward three weeks."
)


def main():
    targets = [
        os.path.join(os.getcwd(), "entry.txt"),
        "/output/entry.txt",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ]
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except Exception:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
