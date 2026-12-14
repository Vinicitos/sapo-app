"""Idempotent reference import. Run after migrations: python -m app.modules.maturity.seed."""

import json
from importlib.resources import files

from sqlalchemy import select

from app.core.database import SessionLocal
from app.modules.maturity.models import Domain, Framework, Question


def import_reference(session):
    name, version = "Assessment da planilha · referência em revisão", "source-v1"
    existing = session.scalar(
        select(Framework).where(Framework.name == name, Framework.version == version)
    )
    if existing:
        return existing
    catalog = json.loads(
        files("app.modules.maturity").joinpath("catalog.json").read_text(encoding="utf-8")
    )
    framework = Framework(name=name, version=version, status="reference")
    session.add(framework)
    session.flush()
    for item in catalog["domains"]:
        domain = Domain(framework_id=framework.id, name=item["name"])
        session.add(domain)
        session.flush()
        for question in item["questions"]:
            session.add(
                Question(
                    domain_id=domain.id,
                    code=question["code"],
                    text=question["text"],
                    description=question["description"],
                    source=question["source"],
                    response_options=question["response_options"],
                )
            )
    session.flush()
    return framework


def main():
    with SessionLocal.begin() as session:
        import_reference(session)
    print("Catálogo de referência importado. Nenhuma resposta ou dado de cliente foi incluído.")


if __name__ == "__main__":
    main()
