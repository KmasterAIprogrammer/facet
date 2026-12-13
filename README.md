# Facet — Intelligent product search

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
