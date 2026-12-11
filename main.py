"""Writes a dog's one-line review of its owner to entry.txt.

A dog has watched its owner pick up after it for years. From where the dog
stands, nobody saves that much of anything without a plan for it.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "Four stars."

REVIEW = (
    f"{RATING} Paul gave up on the deck in May, "
    "but he still collects every one of my poops in little green bags, "
    "so I know he's building something bigger."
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
