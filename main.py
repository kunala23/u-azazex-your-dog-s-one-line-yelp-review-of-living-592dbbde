"""Write this dog's one-line Yelp review of living with its owner.

The competition gate reads /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when the harness sets that variable) and requires UTF-8 text of 1-199
characters, not only white space. There is no local grade: the server judges
the line head to head against the other entries.
"""

import os
from pathlib import Path

# One line, dog's point of view, Yelp shape: rating first, the complaint
# (snoozed walk alarm), the exact household detail (apologising to chairs,
# toast crusts as damages), and the reason this regular keeps coming back.
REVIEW = (
    "★★★★☆ I am the 6 a.m. walk alarm he snoozes, yet he apologises "
    "to every chair he bumps. Damages paid in toast crusts; warm spot kept. "
    "Management hopeless, regular for life."
)


def output_path() -> Path:
    """Where the harness expects entry.txt, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, f"review is {len(REVIEW)} characters"
    assert REVIEW.strip(), "review must not be only white space"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(REVIEW + "\n", encoding="utf-8")
    print(f"wrote {len(REVIEW)} characters to {path}")


if __name__ == "__main__":
    main()
