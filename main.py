"""Funniest Excuse for Sleeping Through Your Alarm - one-line entry."""

import os

LINE = (
    "I heard it at 6:15, told it 'five minutes' out loud, and apparently "
    "my blanket accepted the deal for both of us."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "out"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
