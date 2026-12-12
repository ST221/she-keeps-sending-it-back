"""Writes a dog's one-line review of its owner to entry.txt.

At night the owner stands at the open fridge. To a dog, anyone standing
still at a door is waiting to be let out, so the dog keeps them company.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "Four stars."

REVIEW = (
    f"{RATING} Every night at 1 a.m. Omar stands at the fridge door, holding it open, "
    "waiting to be let out. Nobody ever comes, so I wait with Omar until we both give up. "
    "Would wait again."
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
