# Placement Readiness Analysis

Simple Flask app to run a placement-readiness test and store results in SQLite.

Quick start (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

Next steps:
- Add CSV upload for batch student analysis
- Add visual dashboard (charts) for group readiness
- Add authentication for admin
