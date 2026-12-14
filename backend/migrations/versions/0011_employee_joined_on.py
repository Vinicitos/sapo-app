"""Preserve employee joining dates for awareness participants."""

import sqlalchemy as sa
from alembic import op

revision = "0011"
down_revision = "0010"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("employees", sa.Column("joined_on", sa.Date(), nullable=True))


def downgrade():
    op.drop_column("employees", "joined_on")
