from datetime import date, datetime, timezone

from sqlalchemy import JSON, CheckConstraint, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.dialects.mysql import LONGTEXT
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.core.types import UTCDateTime


class ActionPlan(Base):
    __tablename__ = "action_plans"
    __table_args__ = (
        UniqueConstraint("assessment_id", "question_id", name="one_action_per_question"),
        CheckConstraint(
            "status IN ('planned', 'in_progress', 'done', 'cancelled')", name="action_status"
        ),
        CheckConstraint("revision >= 0", name="action_revision"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    assessment_id: Mapped[int] = mapped_column(ForeignKey("assessments.id"), index=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id"))
    assessment_revision: Mapped[int] = mapped_column()
    answer_snapshot: Mapped[str] = mapped_column(String(200))
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(String(4000))
    priority: Mapped[str] = mapped_column(String(20), default="medium", server_default="medium")
    responsible: Mapped[str] = mapped_column(String(200))
    due_date: Mapped[date | None] = mapped_column()
    status: Mapped[str] = mapped_column(String(30), default="planned")
    evidence: Mapped[str] = mapped_column(String(4000), default="")
    document_id: Mapped[str] = mapped_column(String(100))
    document_sha256: Mapped[str] = mapped_column(String(64))
    document_commit: Mapped[str] = mapped_column(String(40))
    document_markdown: Mapped[str] = mapped_column(Text().with_variant(LONGTEXT(), "mysql", "mariadb"))
    generation: Mapped[dict | None] = mapped_column(JSON(), nullable=True)
    revision: Mapped[int] = mapped_column(default=0)
    updated_at: Mapped[datetime] = mapped_column(
        UTCDateTime(), default=lambda: datetime.now(timezone.utc)
    )


class ActionEvolution(Base):
    __tablename__ = "action_evolutions"
    __table_args__ = (
        UniqueConstraint("action_id", "action_revision", name="one_evolution_per_revision"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    batch_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    action_id: Mapped[int] = mapped_column(ForeignKey("action_plans.id"), index=True)
    action_revision: Mapped[int] = mapped_column()
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    previous_value: Mapped[str] = mapped_column(String(200))
    value: Mapped[str] = mapped_column(String(200))
    evidence: Mapped[str] = mapped_column(String(4000))
    created_at: Mapped[datetime] = mapped_column(
        UTCDateTime(), default=lambda: datetime.now(timezone.utc)
    )
