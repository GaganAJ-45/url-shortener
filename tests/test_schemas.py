import pytest
from pydantic import ValidationError

from app.schemas.url import ShortenRequest


def test_shorten_request_accepts_http_url():
    request = ShortenRequest(url="https://example.com/path")
    assert str(request.url) == "https://example.com/path"


def test_shorten_request_rejects_invalid_url():
    with pytest.raises(ValidationError):
        ShortenRequest(url="not-a-url")

