from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.access import current_identity, require_company
from app.core.database import get_session
from app.modules.organizations.models import Organization

router = APIRouter(
    prefix="/organizations", tags=["Organizations"], dependencies=[Depends(require_company)]
)


class OrganizationRead(BaseModel):
    id: int
    name: str
    slug: str
    model_config = ConfigDict(from_attributes=True)


@router.get("", response_model=list[OrganizationRead])
def list_organizations(
    session: Annotated[Session, Depends(get_session)], identity=Depends(current_identity)
):
    return session.scalars(
        select(Organization).where(Organization.id == identity["organization_id"])
    ).all()
