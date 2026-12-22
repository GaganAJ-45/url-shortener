"""add click analytics"""

from alembic import op
import sqlalchemy as sa

revision = "0003_add_analytics"
down_revision = "0002_add_expiration"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("urls", sa.Column("click_count", sa.Integer(), nullable=False, server_default="0"))
    op.create_table(
        "url_clicks",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("url_id", sa.Integer(), nullable=False),
        sa.Column("clicked_at", sa.DateTime(), server_default=sa.func.now(), nullable=False),
        sa.Column("ip_hash", sa.String(length=64), nullable=True),
        sa.Column("user_agent", sa.String(length=512), nullable=True),
        sa.Column("referer", sa.String(length=2048), nullable=True),
    )
    op.create_index("ix_url_clicks_url_id", "url_clicks", ["url_id"])


def downgrade() -> None:
    op.drop_index("ix_url_clicks_url_id", table_name="url_clicks")
    op.drop_table("url_clicks")
    op.drop_column("urls", "click_count")

