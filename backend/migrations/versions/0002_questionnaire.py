"""Questionnaire reference and saved progress."""

import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("questions", sa.Column("code", sa.String(30), nullable=True))
    op.add_column("questions", sa.Column("description", sa.String(4000), nullable=True))
    op.add_column("questions", sa.Column("source", sa.String(200), nullable=True))
    op.add_column("questions", sa.Column("response_options", sa.JSON(), nullable=True))
    op.add_column(
        "assessments",
        sa.Column("title", sa.String(200), nullable=False, server_default="Assessment"),
    )
    op.add_column(
        "assessments", sa.Column("revision", sa.Integer(), nullable=False, server_default="0")
    )
    op.create_table(
        "assessment_domain_notes",
        sa.Column("assessment_id", sa.Integer(), sa.ForeignKey("assessments.id"), primary_key=True),
        sa.Column("domain_id", sa.Integer(), sa.ForeignKey("domains.id"), primary_key=True),
        sa.Column("text", sa.String(4000), nullable=False),
    )


def downgrade():
    op.drop_table("assessment_domain_notes")
    op.drop_column("assessments", "revision")
    op.drop_column("assessments", "title")
    op.drop_column("questions", "response_options")
    op.drop_column("questions", "source")
    op.drop_column("questions", "description")
    op.drop_column("questions", "code")
