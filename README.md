# URL Shortener Service

## Setup

```bash
pip install -r requirements.txt
python -m flask --app app.main run
```

## Endpoints

- POST /api/shorten
- GET /<short_code>
- GET /api/stats/<short_code>

## Run tests

```bash
pytest
```