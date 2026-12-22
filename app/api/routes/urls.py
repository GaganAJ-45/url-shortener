from datetime import datetime, timezone
import hashlib

from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from ...core.config import settings
from ...database.connection import get_db
from ...models.url import URLRecord
from ...repositories.url_repository import (
    save_url,
    get_url, record_click, get_recent_clicks
)
from ...schemas.url import (ShortenRequest, ShortenResponse, AnalyticsResponse,
                            ClickResponse)
from ...services.short_code import generate_short_code


router = APIRouter(tags=["urls"])


@router.post("/shorten", response_model=ShortenResponse)
def shorten_url(
    payload: ShortenRequest,
    db: Session = Depends(get_db)
):
    original_url = str(payload.url)

    code = payload.alias or generate_short_code(db)
    if payload.alias and get_url(db, payload.alias) is not None:
        raise HTTPException(status_code=409, detail="Alias is already in use")

    record = URLRecord(
        short_code=code,
        original_url=original_url,
        expires_at=payload.expires_at
    )

    save_url(db, record)

    return ShortenResponse(
        short_code=code,
        short_url=f"{settings.base_url}/{code}",
        original_url=original_url,
        expires_at=record.expires_at,
    )


@router.get("/{short_code}")
def redirect_to_original(
    short_code: str,
    request: Request,
    db: Session = Depends(get_db)
):
    record = get_url(db, short_code)

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Short code not found"
        )

    if record.expires_at is not None and record.expires_at <= datetime.now(timezone.utc).replace(tzinfo=None):
        raise HTTPException(status_code=410, detail="This short URL has expired")

    client_ip = request.client.host if request.client else None
    ip_hash = None
    if client_ip:
        ip_hash = hashlib.sha256(
            f"{settings.analytics_hash_salt}:{client_ip}".encode()
        ).hexdigest()
    record_click(db, record, ip_hash, request.headers.get("user-agent"),
                 request.headers.get("referer"))

    return RedirectResponse(url=record.original_url)


@router.get("/analytics/{short_code}", response_model=AnalyticsResponse)
def analytics(short_code: str, db: Session = Depends(get_db)):
    record = get_url(db, short_code)
    if record is None:
        raise HTTPException(status_code=404, detail="Short code not found")
    return AnalyticsResponse(
        short_code=record.short_code,
        original_url=record.original_url,
        total_clicks=record.click_count,
        created_at=record.created_at,
        expires_at=record.expires_at,
        recent_clicks=[ClickResponse(
            clicked_at=click.clicked_at,
            user_agent=click.user_agent,
            referer=click.referer,
        ) for click in get_recent_clicks(db, record)],
    )
