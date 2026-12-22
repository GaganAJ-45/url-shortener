# URL Shortener

A small FastAPI service that creates short URLs and redirects requests to their original destinations. URL records are stored with SQLAlchemy in MySQL.

## Setup

1. Create and activate a virtual environment.
2. Install the project and development tools:

   ```powershell
   python -m pip install -e ".[dev]"
   ```

3. Copy `.env` values into your environment and update `DATABASE_URL` for your local MySQL instance.
4. Apply migrations with Alembic, then start the API:

   ```powershell
   alembic upgrade head
   uvicorn app.main:app --reload
   ```

The interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## Endpoints

- `POST /shorten` with `{ "url": "https://example.com", "alias": "docs", "expires_at": "2030-01-01T00:00:00Z" }` returns a short code and URL. `alias` and `expires_at` are optional.
- `GET /{short_code}` redirects to the stored original URL.

Invalid URLs, malformed aliases, and invalid expiration dates return `422`. An alias already in use returns `409`; an expired link returns `410`.

## Tests

Run `pytest` from the project root. The included tests validate request schema behavior and do not require a live database.

