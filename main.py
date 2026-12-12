"""Writes a dog's one-line review of its owner to entry.txt.

The owner comes home smelling of other dogs and acts as if nothing happened.
The dog reviews the home the way a suspicious partner would.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "Four stars."

REVIEW = (
    f"{RATING} Ines comes home smelling of two other dogs and a cat, says \"it's nothing,\" "
    "and still expects me to sleep on her feet like we're fine. "
    "Will stay, but we need to talk."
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
