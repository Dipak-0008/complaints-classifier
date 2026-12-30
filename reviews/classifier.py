"""Theme and sentiment for TiffinRocket reviews, and the weekly report."""
from __future__ import annotations

import csv
from collections import Counter
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

from .model import classify_by_model, train
from .rules import classify_by_rules

THEMES = ("late_delivery", "cold_food", "wrong_item", "rude_staff", "price", "app_issue", "other")
SENTIMENTS = ("positive", "negative", "neutral")
DATA = Path(__file__).resolve().parents[1] / "data" / "reviews.csv"


def load_reviews(path: str | Path = DATA) -> list[dict]:
    """Every row of reviews.csv as a dict of strings."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@lru_cache(maxsize=1)
def trained_models() -> dict:
    """Train once, the first time a review has to be classified."""
    return train(load_reviews())


def classify(texts: list[str]) -> list[dict]:
    """One {"theme", "sentiment"} per text, in the same order."""
    if not texts:
        return []
    return classify_by_model(trained_models(), texts)


def label_all(reviews: list[dict]) -> list[dict]:
    """Keep the labels a review already has; classify only the others."""
    missing = [r for r in reviews if not (r.get("theme") and r.get("sentiment"))]
    guesses = iter(classify([r["text"] for r in missing]))
    return [r if r.get("theme") and r.get("sentiment") else next(guesses) for r in reviews]


def clear_example(texts: list[str], theme: str) -> str:
    """The first review whose words also point to the theme, so a wrong label is not shown."""
    for text, guess in zip(texts, classify_by_rules(texts)):
        if guess == {"theme": theme, "sentiment": "negative"}:
            return text
    return texts[0]


def weekly_report(reviews: list[dict], week_start: str) -> list[dict]:
    """The top 3 negative themes in one week, with a count and the earliest example."""
    start = date.fromisoformat(week_start)
    week = [r for r in reviews if start <= date.fromisoformat(r["date"]) < start + timedelta(days=7)]
    week.sort(key=lambda r: r["date"])
    problems = [(label["theme"], r["text"]) for r, label in zip(week, label_all(week))
                if label["sentiment"] == "negative" and label["theme"] != "other"]
    counts = Counter(theme for theme, _ in problems)
    top = sorted(counts, key=lambda theme: (-counts[theme], theme))[:3]
    return [{"theme": theme, "count": counts[theme],
             "example": clear_example([text for found, text in problems if found == theme], theme)} for theme in top]
