from sqlalchemy import inspect

from .database.connection import engine
from .database.base import Base
from .models.url import URLRecord


Base.metadata.create_all(bind=engine)

inspector = inspect(engine)

print("Tables created successfully!")

print("Available tables:", inspector.get_table_names())