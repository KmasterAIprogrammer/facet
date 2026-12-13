# Facet — Intelligent product search


<img width="2416" height="1490" alt="facet1" src="https://github.com/user-attachments/assets/5d666ea8-7a67-4421-aef3-bf386f17bfd8" />

**1. Technologies used**

| Technology | Purpose |
|---|---|
| Python | Backend and search logic |
| Scikit-learn | Machine learning and information retrieval |
| TF-IDF | Text vectorization |
| Character N-grams | Partial word and spelling similarity |
| Cosine similarity | Product relevance scoring |
| Regex | Query and constraint extraction |
| FastAPI | REST API |
| Pydantic | Input validation |
| Uvicorn | Application server |
| HTML, CSS, JavaScript | Interactive UI |
| unittest, HTTPX | Automated testing |

**2. Features and how they work**
| Feature | Implementation | Type |
|---|---|---|
| Query vectorization | TF-IDF | ML/NLP |
| Product indexing | TF-IDF | ML/NLP |
| Partial word matching | Character N-grams | NLP |
| Relevance calculation | Cosine similarity | Mathematics |
| Price extraction | Regex | Rules |
| Product category detection | Regex | Rules |
| Color and material detection | Keyword matching | Rules |
| Negative attributes | Exclusion filters | Rules |
| Stock verification | Python comparison | Rules |
| Product ranking | Similarity sorting | Algorithm |
| Product ID export | Clipboard API | JavaScript |


Rank 11 fictional products with character n-gram TF-IDF. Try **black chairs under €149 in stock**. Forma costs exactly €149 and should be excluded. Switch to **up to €149** to include it. Copy ranked IDs for a downstream store.

The engine combines cosine similarity with explicit stock, euro price and attribute checks. Read the required attribute vocabulary in engine.py. Use English queries with under, below, above, over, up to, in stock or without followed by a single attribute. Unrecognized words are soft ranking signals. This small example does not support arbitrary negation, currency conversion or semantic embeddings. Scores measure text overlap.

For a larger catalog, rebuild the index when the catalog changes and measure recall and filter violations on independently labeled queries.

## Quick start

Use Python 3.11 or 3.12. From this directory, create an environment with `python -m venv .venv`. Activate it using `.venv\Scripts\activate.bat` in Windows Command Prompt or `source .venv/bin/activate` on macOS or Linux.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open [the app](http://127.0.0.1:8000) or [interactive API docs](http://127.0.0.1:8000/docs). The POST route is `/api`. Run one app at a time or choose different ports. The default mode requires no model download or API key.

## Browser checks

The GitHub Actions workflow runs checks and uploads preview.png as a workflow artifact. To run the browser check locally with the server running, install Python 3.12 and execute `python -m pip install playwright`, `python -m playwright install chromium` and `python smoke.py`. Browser checks use the default settings and never request real model inference.

Designed for local demos. Keep the server bound to loopback. Apache-2.0 covers the included source. Third-party dependencies and models retain their own terms.
