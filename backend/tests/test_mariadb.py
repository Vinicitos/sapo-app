"""Run against a disposable database only; CI supplies TEST_DATABASE_URL."""

import os

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.modules.maturity.models import Assessment
from app.modules.maturity.schemas import AssessmentCreate, ProgressWrite
from app.modules.maturity.seed import import_reference
from app.modules.maturity.services import create_assessment, save_progress
from app.modules.organizations.models import Organization


@pytest.mark.skipif(
    not os.getenv("TEST_DATABASE_URL"), reason="Disposable MariaDB not available"
)
def test_mariadb_migration_and_saved_progress():
    engine = create_engine(os.environ["TEST_DATABASE_URL"])
    config = Config("alembic.ini")
    try:
        with engine.connect() as connection:
            config.attributes["connection"] = connection
            command.upgrade(config, "head")
            command.check(config)
        with Session(engine) as session:
            framework = import_reference(session)
            organization = Organization(name="CI only", slug="ci-only")
            session.add(organization)
            session.commit()
            data = create_assessment(
                session, organization.id, AssessmentCreate(title="CI", framework_id=framework.id)
            )
            q = data["domains"][0]["questions"][0]
            saved = save_progress(
                session,
                organization.id,
                data["id"],
                ProgressWrite.model_validate(
                    {
                        "revision": 0,
                        "answers": [{"question_id": q["id"], "value": q["response_options"][0]}],
                    }
                ),
            )
            assert saved["answered"] == 1
            assessment_id = saved["id"]
        with engine.connect() as connection:
            config.attributes["connection"] = connection
            command.downgrade(config, "0001")
            command.upgrade(config, "head")
            command.check(config)
        with Session(engine) as session:
            assert session.get(Assessment, assessment_id).title == "Assessment"
        with engine.connect() as connection:
            config.attributes["connection"] = connection
            command.downgrade(config, "base")
            command.upgrade(config, "head")
            command.check(config)
    finally:
        engine.dispose()
