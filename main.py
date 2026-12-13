"""Write a one-line product review of being human to /output/entry.txt.

The review is a single sentence of at most 25 words, closing with a
star rating, as the competition brief asks.
"""

import os

TITLE = "Fridge Mission Deleted"

REVIEW = (
    "Would not buy again: brain remembers 2009 lyrics, forgets why I "
    "opened the fridge, and my bladder books 3 a.m. meetings: "
    "\u2605\u2605\u2606\u2606\u2606"
)


def check(review: str) -> str:
    """Hold the review to the brief before it is written out."""
    assert 1 <= len(review) <= 180, "entry must be 1-180 characters"
    assert len(review.split()) <= 25, "review must be 25 words or fewer"
    assert review.rstrip().endswith("\u2606"), "review must close with stars"
    assert "\n" not in review, "review must stay on one line"
    return review


def output_path() -> str:
    """Return /output/entry.txt, falling back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> None:
    text = check(REVIEW)
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
