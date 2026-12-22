from datetime import datetime, timezone

from pydantic import BaseModel, Field, HttpUrl, field_validator


class ShortenRequest(BaseModel):
    url: HttpUrl
    alias: str | None = Field(default=None, min_length=3, max_length=20,
                              pattern=r"^[A-Za-z0-9_-]+$")
    expires_at: datetime | None = None

    @field_validator("expires_at")
    @classmethod
    def expiration_must_be_in_future(cls, value: datetime | None):
        if value is not None:
            if value.tzinfo is None:
                raise ValueError("expires_at must include a timezone")
            if value <= datetime.now(timezone.utc):
                raise ValueError("expires_at must be in the future")
        return value


class ShortenResponse(BaseModel):
    short_code: str
    short_url: str
    original_url: str
    expires_at: datetime | None = None


class ClickResponse(BaseModel):
    clicked_at: datetime
    user_agent: str | None = None
    referer: str | None = None


class AnalyticsResponse(BaseModel):
    short_code: str
    original_url: str
    total_clicks: int
    created_at: datetime
    expires_at: datetime | None = None
    recent_clicks: list[ClickResponse]
