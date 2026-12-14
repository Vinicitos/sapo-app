from typing import Literal

from pydantic import BaseModel, Field


class PolicyApproval(BaseModel):
    proposal_hash: str = Field(pattern=r"^[a-f0-9]{64}$")
    overall_method: Literal["none", "equal_domains", "by_points"]
    reviewed_and_applicable: Literal[True]


class CompleteWrite(BaseModel):
    revision: int = Field(ge=0)
    policy_id: int = Field(gt=0)
