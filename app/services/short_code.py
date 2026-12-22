import secrets
import string

from sqlalchemy.orm import Session

from ..core.config import settings
from ..repositories.url_repository import code_exists


ALPHABET = string.ascii_letters + string.digits


def generate_short_code(db: Session) -> str:

    while True:
        code = "".join(
            secrets.choice(ALPHABET)
            for _ in range(settings.code_length)
        )

        if not code_exists(db, code):
            return code