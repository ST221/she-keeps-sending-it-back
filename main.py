"""Writes a dog's one-line review of its owner to entry.txt.

The dog is the one serving breakfast. Sending a dish back is what the owner
does wrong, and toast in bed is the evidence the dog reasons from.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "Two stars."

REVIEW = (
    f"{RATING} Denise has sent back the same pigeon four mornings running, "
    "so tonight I'm serving it in bed, because that's where she eats toast "
    "and she has never once sent back toast."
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
