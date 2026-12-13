import re
from sklearn.feature_extraction.text import TfidfVectorizer

# Prices are whole euros in the small, fictional demo catalogue.
items = [
    ("C01", "Alder", "chair black mesh adjustable arms", 129, 6),
    ("C02", "Breeze", "chair black mesh lumbar support", 99, 2),
    ("C03", "Moss", "chair green fabric adjustable arms", 119, 0),
    ("C04", "Forma", "chair black leather adjustable arms", 149, 3),
    ("C05", "Vale", "chair white mesh lumbar support", 165, 8),
    ("D01", "Lift", "desk oak standing electric", 325, 7),
    ("D02", "Nook", "desk black compact folding", 89, 4),
    ("D03", "Rise", "desk white standing electric", 260, 0),
    ("L01", "Beam", "lamp black led adjustable", 39, 2),
    ("L02", "Halo", "lamp white led dimmable", 49, 6),
    ("L03", "Sol", "lamp green brass dimmable", 65, 1),
]
vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
index = vectorizer.fit_transform([name + " " + desc for _, name, desc, *_ in items])


def search(query):
    query = query.lower().replace("seat", "chair").replace("light", "lamp")
    prices = re.findall(r"(under|below|over|above|up to) *€?(\d+(?:\.\d+)?)", query)
    exclusions = re.findall(r"(?:without|no|exclude) (\w+)", query)
    positive = re.sub(r"(?:without|no|exclude) \w+", "", query)
    required = set(re.findall(r"\b(chair|lamp|desk|black|white|green|mesh|leather|oak|led|fabric|standing)s?\b", positive))
    # Normalized TF-IDF vectors make a dot product equal to cosine similarity.
    scores = (index @ vectorizer.transform([positive]).T).toarray().ravel()
    hits = []
    for (sku, name, desc, price, stock), score in zip(items, scores):
        attrs = set(desc.split())
        if not required <= attrs or attrs.intersection(exclusions):
            continue
        if "in stock" in query and not stock:
            continue
        if any(not (price <= float(n) if op == "up to" else
                    price < float(n) if op in ("under", "below") else price > float(n))
               for op, n in prices):
            continue
        if not score and not (required or prices or exclusions or "in stock" in query):
            continue
        hits.append(dict(id=sku, name=name, description=desc, price=price,
                         stock=stock, score=round(float(score), 3)))
    return sorted(hits, key=lambda hit: -hit["score"])
