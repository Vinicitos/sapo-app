"""Group new reassessments without rewriting previous observations."""

import sqlalchemy as sa
from alembic import op

revision = "0012"
down_revision = "0011"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("action_evolutions", sa.Column("batch_id", sa.String(36), nullable=True))


def downgrade():
    op.drop_column("action_evolutions", "batch_id")
