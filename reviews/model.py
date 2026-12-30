"""Method 2: a small model that learns from the labelled reviews."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

LABELS = ("theme", "sentiment")


def train(rows: list[dict]) -> dict:
    """One model per label. Letter groups (2 to 5 long) cope with typos."""
    labelled = [r for r in rows if r["theme"] and r["sentiment"]]
    texts = [r["text"] for r in labelled]
    models = {}
    for label in LABELS:
        model = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True),
                              LogisticRegression(C=5, max_iter=1000))
        models[label] = model.fit(texts, [r[label] for r in labelled])
    return models


def classify_by_model(models: dict, texts: list[str]) -> list[dict]:
    guesses = {label: models[label].predict(texts) for label in LABELS}
    return [{label: str(guesses[label][i]) for label in LABELS} for i in range(len(texts))]
