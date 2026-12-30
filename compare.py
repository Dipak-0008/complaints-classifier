"""Test both methods on labelled reviews they did not learn from."""
import random
import time

from reviews import load_reviews
from reviews.model import LABELS, classify_by_model, train
from reviews.rules import classify_by_rules

rows = [r for r in load_reviews() if r["theme"] and r["sentiment"]]
random.Random(1).shuffle(rows)


def score(method) -> None:
    """Five rounds: each fifth of the data is tested once, the rest is for learning."""
    right = dict.fromkeys(LABELS, 0)
    seconds = 0.0
    for part in range(5):
        test = rows[part::5]
        learn = [r for i, r in enumerate(rows) if i % 5 != part]
        classify = method(learn)
        start = time.perf_counter()
        guesses = classify([r["text"] for r in test])
        seconds += time.perf_counter() - start
        for label in LABELS:
            right[label] += sum(g[label] == r[label] for g, r in zip(guesses, test))
    for label in LABELS:
        print(f"  {label} accuracy: {100 * right[label] / len(rows):.1f}%")
    print(f"  seconds per 1,000 reviews: {1000 * seconds / len(rows):.3f}")


print("Keyword rules")
score(lambda learn: classify_by_rules)
print("Trained model")
score(lambda learn: (lambda texts, models=train(learn): classify_by_model(models, texts)))
