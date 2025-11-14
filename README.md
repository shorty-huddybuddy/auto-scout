# Auto-Scout

Auto-Scout is a small Python project that scrapes job listings from a target job board, stores matches in a local SQLite database (`jobs.db`), and exposes a simple Flask UI to view saved results.

**Status:** Minimal scraper + Flask UI. Needs selector tuning for your target job board.

**Contents**
- `scraper.py` — scrape the configured `URL`, filter by `KEYWORDS`, save matches to the DB.
- `database.py` — SQLite helpers (create table, add job, list jobs).
- `app.py` — Flask app to view stored jobs (`/` route renders `templates/index.html`).
- `templates/index.html` — simple UI for job list.

**Prerequisites**
- Python 3.10+ (3.11 recommended)
- Git (to publish to GitHub)

Quick install (PowerShell)

```powershell
# Create and activate a virtual environment (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

Run the scraper (will create `jobs.db`):

```powershell
python scraper.py
```

Run the web app (open http://127.0.0.1:5000):

```powershell
python app.py
```

Tuning the scraper
- Edit `scraper.py` and set `URL` to your target job board.
- Use your browser's Inspector (F12) to find selectors for the listing container, title and link. Update the selectors near the top of the scraping logic in `scraper.py` when needed.
- The script includes a fallback that scans anchors for keyword matches; you can tighten matching by requiring parts of the URL path or domain.

Publishing to GitHub

```powershell
git init
git add .
git commit -m "Initial commit — Auto-Scout"
# Create a repository on GitHub (via web or GitHub CLI), then add remote and push:
git remote add origin https://github.com/<your-username>/<repo-name>.git
git branch -M main
git push -u origin main
```

CI
- A basic GitHub Actions workflow is included at `.github/workflows/python-app.yml` which installs dependencies and checks Python syntax.

Files added in this commit
- `README.md`, `requirements.txt`, `.gitignore`, `LICENSE` (MIT), `.github/workflows/python-app.yml`

If you want, I can:
- Add a `requirements.txt`-pinned versions file, or
- Create a small test that verifies DB and template rendering, or
- Help you create the remote GitHub repo and push from here.
