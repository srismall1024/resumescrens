# AI Career Screener — Deployment Guide

This is a Flask app. It needs a Python server to run (not static hosting like
GitHub Pages) because it processes uploaded PDFs and runs a sentence-embedding
model server-side.

## Fastest path: Render.com (free tier available)

1. Create a GitHub repo and push this folder to it.
2. Go to https://render.com → **New +** → **Blueprint** → connect your repo.
   Render will read `render.yaml` automatically and configure everything.
   (Or: **New +** → **Web Service**, connect the repo, and set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app --bind 0.0.0.0:$PORT --timeout 120`)
3. Click **Deploy**. First build takes several minutes (torch + sentence-transformers
   are large downloads).
4. Once live, Render gives you a URL like `https://ai-career-screener.onrender.com`.

**Memory warning:** `torch` + `sentence-transformers` need more RAM than Render's
free tier (512MB) reliably offers. If the app crashes on startup or on first
upload, upgrade to the Starter plan (has more RAM), or see the "lighter model"
note below.

## Alternative: Railway.app

1. Push this folder to GitHub.
2. On https://railway.app → **New Project** → **Deploy from GitHub repo**.
3. Railway auto-detects the `Procfile` and Python app.
4. Add a **Volume** if you want uploaded files to persist between deploys
   (otherwise they're wiped on every redeploy — which is fine for this app
   since files are only used transiently during a request).

## Running locally first (recommended before deploying)

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000

## Notes on this codebase

- `templates/index.html` and `static/style.css` — Flask requires this exact
  folder layout, which has been set up for you.
- `utils.py` uses spaCy's `en_core_web_sm` model for PII redaction. It's
  pinned as a direct wheel URL in `requirements.txt` so it installs
  automatically (the original `requirements.txt` listed `spacy` but not the
  model itself, which would have made redaction silently do nothing in
  production).
- If free-tier memory is a blocker, the biggest win is swapping
  `sentence-transformers` + `torch` for a smaller embedding approach (e.g.
  TF-IDF + cosine similarity via scikit-learn only) — ask if you'd like this
  done, it would remove the two heaviest dependencies entirely.
