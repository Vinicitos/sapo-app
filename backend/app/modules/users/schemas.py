import re
from datetime import date
from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints, field_validator

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]


class DepartmentWrite(BaseModel):
    name: Text


class DepartmentRead(DepartmentWrite):
    model_config = ConfigDict(from_attributes=True)
    id: int


class DepartmentUpdate(DepartmentWrite):
    previous_name: Text


class EmployeeWrite(BaseModel):
    name: Text
    email: Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=254)]
    department_id: int
    active: bool = True

    @field_validator("email")
    @classmethod
    def email_format(cls, value):
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Invalid email")
        return value.lower()


class EmployeeUpdate(EmployeeWrite):
    revision: int


class EmployeeRead(EmployeeWrite):
    joined_on: date | None = None
    model_config = ConfigDict(from_attributes=True)
    id: int
    revision: int
