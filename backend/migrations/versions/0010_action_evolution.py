"""Versioned automatic action suggestions and append-only reassessments."""

import sqlalchemy as sa
from alembic import op

revision = "0010"
down_revision = "0009"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("action_plans", sa.Column("generation", sa.JSON(), nullable=True))
    op.create_table(
        "action_evolutions",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("action_id", sa.Integer(), sa.ForeignKey("action_plans.id"), nullable=False),
        sa.Column("action_revision", sa.Integer(), nullable=False),
        sa.Column("author_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("previous_value", sa.String(200), nullable=False),
        sa.Column("value", sa.String(200), nullable=False),
        sa.Column("evidence", sa.String(4000), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("action_id", "action_revision", name="one_evolution_per_revision"),
    )
    op.create_index("ix_action_evolutions_action_id", "action_evolutions", ["action_id"])


def downgrade():
    # DROP TABLE removes its indexes; MariaDB needs the FK index until then.
    op.drop_table("action_evolutions")
    op.drop_column("action_plans", "generation")
