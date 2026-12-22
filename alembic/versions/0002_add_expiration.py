"""add expiration timestamp to urls"""

from alembic import op
import sqlalchemy as sa

revision = "0002_add_expiration"
down_revision = "0001_create_urls"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("urls", sa.Column("expires_at", sa.DateTime(), nullable=True))


def downgrade() -> None:
    op.drop_column("urls", "expires_at")

