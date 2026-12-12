"""
Rating logic for restaurants (the "service" layer).

Rules:
  - a rating is 1 to 5 stars
  - one rating per customer per restaurant (the database enforces this)
  - a restaurant's score is the average of its ratings, rounded to 1 decimal
"""

from typing import Optional


def is_valid_stars(stars: int) -> bool:
    return isinstance(stars, int) and not isinstance(stars, bool) and 1 <= stars <= 5


def average(stars: list[int]) -> Optional[float]:
    if not stars:
        return None
    return round(sum(stars) / len(stars), 1)
