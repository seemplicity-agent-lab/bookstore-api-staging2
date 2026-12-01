# bookstore-api

A small Flask service behind an online bookstore: catalog search, previews, sales reports, catalog imports and customer accounts.

> This repository is part of a hiring exercise and is **intentionally insecure**. Do not deploy it.

## Run

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
python run.py
```

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/books`, `/books/<id>` | Catalog |
| GET | `/books/search?q=` | Search by title or author |
| GET | `/books/<id>/preview?highlight=` | HTML preview with search-term highlighting |
| POST | `/books/<id>/cover` | Fetch a cover image from a URL |
| POST | `/imports/catalog` | Bulk import books from YAML |
| GET | `/reports/<name>`, `/reports/archive/<name>` | Download a report, plain or gzipped |
| GET | `/catalog/<name>` | Public catalog exports |
| POST | `/register`, `/login` | Customer accounts |
