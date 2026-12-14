"""Account registration awaiting local administrator approval."""

import sqlalchemy as sa
from alembic import op

revision = "0009"
down_revision = "0008"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "signup_requests",
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id"), primary_key=True),
        sa.Column(
            "organization_id", sa.Integer(), sa.ForeignKey("organizations.id"), nullable=False
        ),
    )
    op.create_index("ix_signup_requests_organization_id", "signup_requests", ["organization_id"])


def downgrade():
    # DROP TABLE removes its indexes; MariaDB needs the FK index until then.
    op.drop_table("signup_requests")
