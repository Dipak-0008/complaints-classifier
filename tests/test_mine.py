"""Tests for the tricky cases: sarcasm, two problems, week edges and ties."""
from reviews import classify, weekly_report
from reviews.rules import classify_by_rules


def review(day, theme, text):
    return {"date": f"2026-10-{day:02d}", "text": text, "theme": theme, "sentiment": "negative"}


def test_sarcasm_is_negative():
    assert classify(["great, only 90 minutes late"])[0]["sentiment"] == "negative"


def test_rules_pick_the_first_of_two_problems():
    assert classify_by_rules(["food was cold and the rider was rude"])[0]["theme"] == "cold_food"


def test_week_covers_exactly_seven_days():
    reviews = [review(11, "price", "inside"), review(12, "price", "outside")]
    assert weekly_report(reviews, "2026-10-05") == [{"theme": "price", "count": 1, "example": "inside"}]


def test_tied_themes_are_alphabetical():
    reviews = [review(5, "price", "a"), review(5, "cold_food", "b")]
    assert [p["theme"] for p in weekly_report(reviews, "2026-10-05")] == ["cold_food", "price"]
