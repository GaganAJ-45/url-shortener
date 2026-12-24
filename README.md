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

Run the test suite from the project root:

```powershell
pytest -q
```

## Docker

Build the image from the project root:

```powershell
docker build -t url-shortener .
```

Pass environment variables at runtime instead of copying `.env` into the image:

```powershell
docker run --env-file .env -p 8000:8000 url-shortener
```

The container starts `app.main:app` with Uvicorn on `0.0.0.0`. Its port defaults to `8000` and can be overridden with the `PORT` environment variable.

### Docker Hub

The published image is available at [gaganaj45/url-shortener on Docker Hub](https://hub.docker.com/r/gaganaj45/url-shortener).

Pull version `2.0` with:

```bash
docker pull gaganaj45/url-shortener:2.0
```

Before running the image, create a local `.env.docker` file. Copy the required variable names from `.env.example` and replace the placeholders with values for the environment where the container will run:

```env
DATABASE_URL=mysql+pymysql://username:password@host:3306/url_shortener
BASE_URL=http://127.0.0.1:8000
CODE_LENGTH=6
ANALYTICS_HASH_SALT=replace-with-a-long-random-private-value
```

Do not commit `.env.docker` or share its database password and analytics salt. The `.dockerignore` rules exclude `.env.docker` from the image build context.

Run the downloaded image with:

```bash
docker run -d \
  --name url-shortener \
  -p 8000:8000 \
  --env-file .env.docker \
  gaganaj45/url-shortener:1.0
```

On PowerShell, use backticks for line continuation or place the command on one line:

```powershell
docker run -d --name url-shortener -p 8000:8000 --env-file .env.docker gaganaj45/url-shortener:1.0
```

## Railway deployment notes

Railway provides the `DATABASE_URL` environment variable. The application supports both `mysql://` and `mysql+pymysql://` forms. Configure the remaining variables in Railway's environment settings, then apply migrations with `alembic upgrade head` as part of the release or deployment workflow.

## Security notes

- Keep `.env` out of source control.
- Use `.env.example` only as a placeholder template.
- Never commit database passwords or analytics salts.
- Set `ANALYTICS_HASH_SALT` to a long private random value in each environment.
