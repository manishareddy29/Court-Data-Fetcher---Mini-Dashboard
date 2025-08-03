# Court-Data Fetcher & Mini-Dashboard

## Court Used
Faridabad District Court – easy layout, stable scraping.

## Features
- Inputs: Case type, number, year
- Fetches latest order/judgment, parties, hearing dates
- Saves raw response to SQLite

## Setup
```bash
pip install -r requirements.txt
playwright install
python app.py
