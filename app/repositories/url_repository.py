from sqlalchemy.orm import Session

from ..models.url import URLClick, URLRecord


def save_url(db: Session, record: URLRecord):
    db.add(record)
    db.commit()
    db.refresh(record)

    return record


def get_url(db: Session, short_code: str):
    return db.query(URLRecord).filter(
        URLRecord.short_code == short_code
    ).first()


def code_exists(db: Session, short_code: str):
    return db.query(URLRecord).filter(
        URLRecord.short_code == short_code
    ).first() is not None


def record_click(db: Session, record: URLRecord, ip_hash: str | None,
                 user_agent: str | None, referer: str | None):
    record.click_count += 1
    db.add(URLClick(url_id=record.id, ip_hash=ip_hash,
                    user_agent=user_agent, referer=referer))
    db.commit()


def get_recent_clicks(db: Session, record: URLRecord, limit: int = 20):
    return db.query(URLClick).filter(URLClick.url_id == record.id).order_by(
        URLClick.clicked_at.desc()
    ).limit(limit).all()
