"""Writes a dog's one-line review of its owner to entry.txt.

The dog thinks staring into the open fridge at midnight is a ritual the
two of them share, and reviews it like a regular. Then, as on Yelp, an
update: the owner broke the ritual, and the rating falls with it.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "Five stars."

REVIEW = (
    f"{RATING} At midnight Omar opens the cold box and we stare into it together "
    "in silence. We never take anything. It's our thing. "
    "UPDATE: he took the cheese and didn't share. One star."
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
