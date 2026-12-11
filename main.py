"""Writes a dog's one-line review of its owner to entry.txt.

A dog hears its favourite word all day long, said to everyone but the dog.
From where the dog stands, only one explanation covers all those walks.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "Four stars."

REVIEW = (
    f"{RATING} Ines says \"walk\" to the neighbor, \"walk\" on the phone, "
    "\"walk\" to her plants, and we go on maybe one, "
    "so either she's a liar or there's a second dog I haven't met."
)


def problems(review: str) -> list[str]:
    """Lists what is wrong with a review; empty means it may be entered."""
    found = []
    if len(review) > MAX_CHARS:
        found.append(f"{len(review)} characters, limit {MAX_CHARS}")
    if not review.startswith(RATING):
        found.append("a review opens with its rating")
    if len(review.splitlines()) != 1:
        found.append("the review must be one line")
    return found


def main() -> None:
    found = problems(REVIEW)
    if found:
        raise SystemExit("review refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
