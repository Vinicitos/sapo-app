from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class AssessmentCreate(BaseModel):
    framework_id: int
    title: str = Field(min_length=1, max_length=200)

    @field_validator("title")
    @classmethod
    def title_not_blank(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("Informe o nome da avaliação")
        return value


class AnswerWrite(BaseModel):
    question_id: int
    value: str | None = Field(default=None, max_length=200)
    evidence: str | None = Field(default=None, max_length=4000)


class NoteWrite(BaseModel):
    domain_id: int
    text: str = Field(max_length=4000)


class ProgressWrite(BaseModel):
    revision: int = Field(ge=0)
    answers: list[AnswerWrite] = Field(default_factory=list, max_length=200)
    notes: list[NoteWrite] = Field(default_factory=list, max_length=20)

    @model_validator(mode="after")
    def unique_entries(self):
        if len({a.question_id for a in self.answers}) != len(self.answers):
            raise ValueError("Pergunta duplicada")
        if len({n.domain_id for n in self.notes}) != len(self.notes):
            raise ValueError("Domínio duplicado")
        return self


class RevisionWrite(BaseModel):
    revision: int = Field(ge=0)


class FrameworkRead(BaseModel):
    id: int
    name: str
    version: str
    status: str
    model_config = ConfigDict(from_attributes=True)


class AssessmentSummary(BaseModel):
    id: int
    title: str
    framework_id: int
    status: str
    revision: int
    answered: int
    total: int


class QuestionRead(BaseModel):
    id: int
    code: str | None
    text: str
    description: str | None
    source: str | None
    response_options: list[str]
    value: str | None
    evidence: str | None


class DomainRead(BaseModel):
    id: int
    name: str
    answered: int
    total: int
    note: str
    questions: list[QuestionRead]


class AssessmentRead(AssessmentSummary):
    organization_id: int
    framework: FrameworkRead
    domains: list[DomainRead]
    wording_version: str | None = None
    scoring_status: str = "pending_methodology_review"
