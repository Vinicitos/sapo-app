from datetime import date
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

Short = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]
Long = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)]


class Activity(BaseModel):
    title: Short
    theme: Short
    date: date
    responsible: Short
    indicator: Short
    target: Short


class PlanWrite(BaseModel):
    title: Short
    objectives: Long
    audience: Long
    themes: Long
    responsible: Short
    indicators: Long
    start_date: date
    end_date: date
    assessment_id: int | None = None
    status: Literal["draft", "planned", "archived"] = "draft"
    activities: list[Activity] = Field(default_factory=list, max_length=100)

    @model_validator(mode="after")
    def dates_valid(self):
        if self.end_date < self.start_date or any(
            not self.start_date <= a.date <= self.end_date for a in self.activities
        ):
            raise ValueError("Invalid planning dates")
        return self


class PlanUpdate(PlanWrite):
    revision: int = Field(ge=0)


class PlanRead(PlanUpdate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    organization_id: int
