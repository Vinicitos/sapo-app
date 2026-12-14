"""Initial MVP schema."""

import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "organizations",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("name", sa.String(200), primary_key=False, nullable=False),
        sa.Column("slug", sa.String(100), primary_key=False, nullable=False),
        sa.UniqueConstraint("slug"),
    )
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("email", sa.String(254), primary_key=False, nullable=False),
        sa.Column("name", sa.String(200), primary_key=False, nullable=False),
        sa.UniqueConstraint("email"),
    )
    op.create_table(
        "departments",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column(
            "organization_id",
            sa.Integer(),
            sa.ForeignKey("organizations.id"),
            primary_key=False,
            nullable=False,
        ),
        sa.Column("name", sa.String(200), primary_key=False, nullable=False),
        sa.UniqueConstraint("organization_id", "name"),
    )
    op.create_table(
        "memberships",
        sa.Column(
            "user_id", sa.Integer(), sa.ForeignKey("users.id"), primary_key=True, nullable=False
        ),
        sa.Column(
            "organization_id",
            sa.Integer(),
            sa.ForeignKey("organizations.id"),
            primary_key=True,
            nullable=False,
        ),
        sa.Column("role", sa.String(30), primary_key=False, nullable=False),
    )
    op.create_table(
        "frameworks",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("name", sa.String(200), primary_key=False, nullable=False),
        sa.Column("version", sa.String(50), primary_key=False, nullable=False),
        sa.Column("status", sa.String(30), primary_key=False, nullable=False),
        sa.UniqueConstraint("name", "version"),
    )
    op.create_table(
        "domains",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column(
            "framework_id",
            sa.Integer(),
            sa.ForeignKey("frameworks.id"),
            primary_key=False,
            nullable=False,
        ),
        sa.Column("name", sa.String(200), primary_key=False, nullable=False),
    )
    op.create_table(
        "questions",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column(
            "domain_id",
            sa.Integer(),
            sa.ForeignKey("domains.id"),
            primary_key=False,
            nullable=False,
        ),
        sa.Column("text", sa.String(4000), primary_key=False, nullable=False),
        sa.Column("weight", sa.Numeric(10, 4), primary_key=False, nullable=False),
        sa.CheckConstraint("weight > 0"),
    )
    op.create_table(
        "assessments",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column(
            "organization_id",
            sa.Integer(),
            sa.ForeignKey("organizations.id"),
            primary_key=False,
            nullable=False,
        ),
        sa.Column(
            "framework_id",
            sa.Integer(),
            sa.ForeignKey("frameworks.id"),
            primary_key=False,
            nullable=False,
        ),
        sa.Column("status", sa.String(30), primary_key=False, nullable=False),
    )
    op.create_table(
        "answers",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column(
            "assessment_id",
            sa.Integer(),
            sa.ForeignKey("assessments.id"),
            primary_key=False,
            nullable=False,
        ),
        sa.Column(
            "question_id",
            sa.Integer(),
            sa.ForeignKey("questions.id"),
            primary_key=False,
            nullable=False,
        ),
        sa.Column("value", sa.String(200), primary_key=False, nullable=False),
        sa.Column("evidence", sa.String(4000), primary_key=False, nullable=True),
        sa.UniqueConstraint("assessment_id", "question_id"),
    )


def downgrade():
    op.drop_table("answers")
    op.drop_table("assessments")
    op.drop_table("questions")
    op.drop_table("domains")
    op.drop_table("frameworks")
    op.drop_table("memberships")
    op.drop_table("departments")
    op.drop_table("users")
    op.drop_table("organizations")
