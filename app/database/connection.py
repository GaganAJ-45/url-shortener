from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from ..core.config import settings


database_url = make_url(settings.database_url)

if database_url.drivername == "mysql":
    database_url = database_url.set(drivername="mysql+pymysql")


engine = create_engine(
    database_url,
    echo=False,
    pool_pre_ping=True
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
