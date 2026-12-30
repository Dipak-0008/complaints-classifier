"""Method 1: keyword rules."""
import re

THEME_WORDS = {
    "late_delivery": ("late", "delay", "waited", "waiting", "nahi aaya", "ho gaye", "slow"),
    "cold_food": ("cold", "thanda", "thandi", "not hot"),
    "wrong_item": ("missing", "wrong", "instead", "got only", "galat"),
    "rude_staff": ("rude", "shouted", "threw", "abused", "behaviour"),
    "price": ("price", "expensive", "costly", "charge", "costs", "mehenga", "value", "rs "),
    "app_issue": ("app ", "crash", "payment", "coupon", "refund", "deducted", "otp", "login"),
}
GOOD_WORDS = ("love", "great", "tasty", "fresh", "good", "accha", "recommended", "on time", "nice")
BAD_WORDS = ("pathetic", "bekaar", "worst", "disappointed", "bad", "rude", "missing", "wrong", "cold",
             "thanda", "late", "not ", "nahi", "\U0001F621", "\U0001F92C", "\U0001F44E", "\U0001F921",
             "\U0001F644", "\U0001F624")


def first_theme(text: str) -> str:
    """The theme whose keyword appears earliest in the review, or "other"."""
    found = []
    for theme, words in THEME_WORDS.items():
        found += [(match.start(), theme) for word in words for match in [re.search(re.escape(word), text)] if match]
    return min(found)[1] if found else "other"


def sentiment(text: str, theme: str) -> str:
    """Bad words win over good words, so that sarcasm such as "great, so late" stays negative."""
    if any(word in text for word in BAD_WORDS) or theme != "other":
        return "negative"
    return "positive" if any(word in text for word in GOOD_WORDS) else "neutral"


def classify_by_rules(texts: list[str]) -> list[dict]:
    results = []
    for text in (t.lower() for t in texts):
        theme = first_theme(text)
        results.append({"theme": theme, "sentiment": sentiment(text, theme)})
    return results
