from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

RequiredText = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)
]


class ActionWrite(BaseModel):
    title: RequiredText
    description: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)
    ]
    priority: Literal["low", "medium", "high"] = "medium"
    responsible: RequiredText
    due_date: date | None = None
    status: Literal["planned", "in_progress", "done", "cancelled"] = "planned"
    evidence: Annotated[str, StringConstraints(strip_whitespace=True, max_length=4000)] = ""


class ActionCreate(ActionWrite):
    question_id: int
    assessment_revision: int
    document_id: Annotated[str, StringConstraints(max_length=100)]


class ActionUpdate(ActionWrite):
    revision: int


class ActionRead(ActionWrite):
    model_config = ConfigDict(from_attributes=True)
    id: int
    assessment_id: int
    question_id: int
    assessment_revision: int
    answer_snapshot: str
    document_id: str
    document_sha256: str
    document_commit: str
    revision: int
    generation: dict | None = None
    updated_at: datetime


class EvolutionWrite(BaseModel):
    revision: int
    value: RequiredText
    evidence: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)
    ]


class EvolutionItem(EvolutionWrite):
    action_id: int = Field(gt=0)


class EvolutionBatch(BaseModel):
    items: list[EvolutionItem] = Field(min_length=1, max_length=73)

    @model_validator(mode="after")
    def unique_actions(self):
        if len({item.action_id for item in self.items}) != len(self.items):
            raise ValueError("Selecione cada tarefa apenas uma vez.")
        return self
