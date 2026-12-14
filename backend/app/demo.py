"""Explicit, atomic fixtures for a dedicated demo database; never run at app startup."""

import os
from datetime import date, timedelta
from random import Random

from sqlalchemy import select
from sqlalchemy.engine import make_url

from app.core import models  # noqa: F401
from app.core.database import SessionLocal
from app.modules.auth.models import Credential, Installation
from app.modules.auth.services import password_hash
from app.modules.awareness.models import ProgramPlan
from app.modules.framework_library.content import content_root, manifest
from app.modules.maturity.action_models import ActionPlan
from app.modules.maturity.models import Answer, Assessment, Domain, DomainNote, Question
from app.modules.maturity.seed import import_reference
from app.modules.organizations.models import Organization
from app.modules.users.models import Department, Employee, Membership, User

DEMO_SLUG = "sapo-demo-fictitious"
DEMO_NAMES = ("Ana Paula Martins", "Bruno Henrique Costa", "Camila Rodrigues Alves")


def seed_demo(session, password):
    if os.environ.get("SAPO_DEMO") != "true":
        raise RuntimeError("Demo requires explicit SAPO_DEMO=true.")
    installation = session.get(Installation, 1)
    if installation:
        organization = session.get(Organization, installation.organization_id)
        if organization.slug != DEMO_SLUG:
            raise RuntimeError("Refusing to seed an existing company installation.")
        return False  # Preserve edits, password changes and additional cycles on restart.
    if session.scalar(select(Organization.id).limit(1)) or session.scalar(select(User.id).limit(1)):
        raise RuntimeError("Demo requires an empty installation.")
    if not password or not 12 <= len(password) <= 128:
        raise RuntimeError("Provide a private demo password of 12–128 characters.")
    framework = import_reference(session)
    organization = Organization(name="Empresa Horizonte · demonstração fictícia", slug=DEMO_SLUG)
    user = User(name="Mariana Souza", email="demo@example.test")
    session.add_all([organization, user])
    session.flush()
    session.add_all(
        [
            Installation(id=1, organization_id=organization.id),
            Membership(user_id=user.id, organization_id=organization.id, role="admin"),
            Credential(user_id=user.id, password_hash=password_hash(password)),
        ]
    )
    assessment = Assessment(
        organization_id=organization.id,
        framework_id=framework.id,
        title="Ciclo demonstrativo · dados fictícios",
        status="awaiting_review",
        revision=2,
    )
    session.add(assessment)
    session.flush()
    domains = session.scalars(
        select(Domain).where(Domain.framework_id == framework.id).order_by(Domain.id)
    ).all()
    questions = session.scalars(
        select(Question)
        .join(Domain)
        .where(Domain.framework_id == framework.id)
        .order_by(Question.id)
    ).all()
    index = manifest()
    document = next(d for d in index["documents"] if d["id"] == "pt-getting-started")
    markdown = content_root().joinpath("documents/pt-getting-started.md").read_text("utf-8")
    action_count = 0
    for position, question in enumerate(questions):
        options = question.response_options
        preferred = ("Completo", "Parcial", "Incompleto")[position % 3]
        value = preferred if preferred in options else ("Sim" if position % 3 == 0 else "Não")
        if value not in options:
            raise RuntimeError("Unexpected response options; review demo fixtures.")
        evidence = {
            "Completo": "Registro fictício: procedimento documentado e revisão periódica registrada.",
            "Sim": "Registro fictício: prática adotada e verificada pela equipe de demonstração.",
            "Parcial": "Registro fictício: prática iniciada; cobertura e acompanhamento ainda pendentes.",
        }.get(
            value, "Registro fictício: lacuna identificada; ação proposta para o próximo período."
        )
        session.add(
            Answer(
                assessment_id=assessment.id, question_id=question.id, value=value, evidence=evidence
            )
        )
        if value not in {"Completo", "Sim"} and action_count < 3:
            session.add(
                ActionPlan(
                    assessment_id=assessment.id,
                    question_id=question.id,
                    assessment_revision=2,
                    answer_snapshot=value,
                    title=f"Revisar prática {question.code} · exemplo fictício",
                    description="Validar a lacuna com o time e documentar a melhoria proposta.",
                    priority="high" if action_count == 0 else "medium",
                    responsible="Equipe de conscientização · demonstração",
                    due_date=date.today() + timedelta(days=30 + action_count * 15),
                    status="in_progress" if action_count == 0 else "planned",
                    evidence="Exemplo fictício: reunião inicial registrada."
                    if action_count == 0
                    else "",
                    document_id=document["id"],
                    document_sha256=document["sha256"],
                    document_commit=index["commit"],
                    document_markdown=markdown,
                )
            )
            action_count += 1
    for domain in domains:
        session.add(
            DomainNote(
                assessment_id=assessment.id,
                domain_id=domain.id,
                text="Cenário fictício: práticas existentes com lacunas de formalização e acompanhamento."
                " As respostas ilustram o uso da aplicação; não comprovam controles reais.",
            )
        )
    for number, name in enumerate(("Tecnologia", "Pessoas", "Operações"), 1):
        department = Department(organization_id=organization.id, name=f"{name} · demonstração")
        session.add(department)
        session.flush()
        session.add(
            Employee(
                organization_id=organization.id,
                department_id=department.id,
                name=DEMO_NAMES[number - 1],
                email=f"person{number}@example.test",
                active=True,
            )
        )
    today = date.today()
    session.add(
        ProgramPlan(
            organization_id=organization.id,
            assessment_id=assessment.id,
            title="Programa de conscientização · demonstração",
            objectives="Formalizar práticas e orientar colaboradores sobre mensagens suspeitas.",
            audience="Colaboradores dos três setores fictícios.",
            themes="Reconhecimento de phishing e comunicação de incidentes.",
            responsible="Equipe de conscientização · demonstração",
            indicators="Metas fictícias: cobertura de participação e compreensão do tema. Sem medição real.",
            start_date=today,
            end_date=today + timedelta(days=90),
            status="planned",
            activities=[
                {
                    "title": "Oficina de mensagens suspeitas · fictícia",
                    "theme": "Phishing",
                    "responsible": "Equipe de demonstração",
                    "date": (today + timedelta(days=15)).isoformat(),
                    "indicator": "Participação",
                    "target": "Meta fictícia: 80% do público",
                }
            ],
        )
    )
    session.flush()
    return True


def seed_program_demo(session):
    from app.modules.awareness.records import ProgramRecord, RecordWrite

    if os.environ.get("SAPO_DEMO") != "true":
        raise RuntimeError("Explicit demo mode required")
    installation = session.get(Installation, 1)
    organization = session.get(Organization, installation.organization_id) if installation else None
    if not organization or organization.slug != DEMO_SLUG:
        raise RuntimeError("Dedicated demo required")
    if session.scalar(
        select(ProgramRecord.id).where(ProgramRecord.organization_id == organization.id).limit(1)
    ):
        return
    employee = session.scalar(
        select(Employee).where(Employee.organization_id == organization.id).order_by(Employee.id)
    )
    if not employee:
        return
    department = session.get(Department, employee.department_id)
    snapshot = {
        "employee_name": employee.name,
        "department_id": department.id,
        "department_name": department.name,
    }
    today = date.today()
    examples = [
        {
            "kind": "phishing",
            "title": "Mensagem suspeita · campanha fictícia",
            "participants": [
                {
                    "employee_id": employee.id,
                    "sent": True,
                    "clicked": False,
                    "reported": True,
                    "data_submitted": False,
                }
            ],
        },
        {
            "kind": "training",
            "title": "Reporte de incidentes · treinamento fictício",
            "participants": [{"employee_id": employee.id, "completed": True}],
        },
        {
            "kind": "schedule",
            "title": "Revisar materiais · marco fictício",
            "date": today + timedelta(days=20),
            "responsible": "Equipe de demonstração",
            "status": "planned",
        },
        {
            "kind": "proactive",
            "title": "Reporte preventivo · exemplo fictício",
            "employee_id": employee.id,
        },
        {
            "kind": "risk",
            "title": "Revisão de risco · exemplo fictício",
            "employee_id": employee.id,
            "score": 2,
            "category": "low",
        },
        {
            "kind": "rules",
            "title": "Metas locais · demonstração",
            "training_target": 89,
            "phishing_target": 25,
        },
    ]
    for theme in [
        "Responsabilidade e Cultura de Segurança",
        "Proteção da informação e confidencialidade",
        "Controle de acesso e credenciais",
        "Uso aceitável dos recursos",
        "Incidentes e reporte",
    ]:
        for pillar in ["knowledge", "behavior"]:
            examples.append(
                {
                    "kind": "measurement",
                    "title": "Resultado declarado · exemplo fictício",
                    "category": pillar,
                    "theme": theme,
                    "score": 3,
                }
            )
    for example in examples:
        payload = RecordWrite.model_validate(
            {
                "date": today,
                "status": "completed",
                "evidence": "Dados fictícios, sem coleta real.",
                "method": "Exemplo demonstrativo v1, sem validade metodológica oficial.",
                **example,
            }
        )
        data = payload.model_dump(mode="json", exclude={"title", "kind"})
        if payload.employee_id:
            data.update(snapshot)
        data["participants"] = [{**participant, **snapshot} for participant in data["participants"]]
        session.add(
            ProgramRecord(
                organization_id=organization.id, kind=payload.kind, title=payload.title, data=data
            )
        )


def seed_campaign_examples(session):
    """Add this version's requested examples once, preserving edits on restart."""
    from app.modules.awareness.records import ProgramRecord, RecordWrite

    if os.environ.get("SAPO_DEMO") != "true":
        raise RuntimeError("Explicit demo mode required")
    installation = session.get(Installation, 1)
    organization = session.get(Organization, installation.organization_id) if installation else None
    if not organization or organization.slug != DEMO_SLUG:
        raise RuntimeError("Dedicated demo required")
    # Serialize repeat runs; the transaction commits all five examples together.
    session.scalar(select(Organization).where(Organization.id == organization.id).with_for_update())
    people = session.scalars(
        select(Employee).where(Employee.organization_id == organization.id).order_by(Employee.id)
    ).all()
    if not people:
        raise RuntimeError("Demo participants required")
    existing = session.scalars(
        select(ProgramRecord).where(ProgramRecord.organization_id == organization.id)
    ).all()
    examples = [
        ("teams", "phishing", "Mensagem do Teams", 90, 0.35, 0.25),
        ("russia", "phishing", "Acesso na Rússia", 60, 0.25, 0.45),
        ("credentials", "training", "Credenciais de acesso", 45, 0.65, 0),
        ("qr-training", "training", "QR Codes", 30, 0.85, 0),
        ("qr-phishing", "phishing", "Escaneie esse QR Code", 14, 0.15, 0.65),
    ]
    added = 0
    for key, kind, title, days, probability, report_probability in examples:
        marker = f"demo-campaigns-v1:{key} |"
        if any(r.data.get("method", "").startswith(marker) for r in existing):
            continue
        random = Random(f"sapo-campaigns-20261009:{key}")
        participants = []
        for person in people[:1000]:
            if kind == "training":
                events = {"completed": random.random() < probability}
            else:
                clicked = random.random() < probability
                events = {
                    "sent": True,
                    "opened": random.random() < 0.8 or clicked,
                    "clicked": clicked,
                    "reported": random.random() < report_probability,
                    "data_submitted": clicked and random.random() < 0.25,
                }
            participants.append({"employee_id": person.id, **events})
        campaign_date = date.today() - timedelta(days=days)
        payload = RecordWrite(
            kind=kind,
            title=title,
            date=campaign_date,
            end_date=campaign_date + timedelta(days=7),
            completed_date=campaign_date + timedelta(days=7),
            responsible="Equipe de conscientização · demonstração",
            status="completed",
            theme=title,
            evidence="Resultados aleatórios fictícios. Nenhum e-mail enviado ou treinamento realizado.",
            method=marker
            + " resultados pseudorrandômicos, somente demonstração; sem validade metodológica.",
            participants=participants,
        )
        data = payload.model_dump(mode="json", exclude={"title", "kind"})
        snapshots = {
            p.id: {
                "employee_name": p.name,
                "department_id": p.department_id,
                "department_name": session.get(Department, p.department_id).name,
            }
            for p in people[:1000]
        }
        data["participants"] = [{**p, **snapshots[p["employee_id"]]} for p in data["participants"]]
        record = ProgramRecord(organization_id=organization.id, kind=kind, title=title, data=data)
        session.add(record)
        existing.append(record)
        added += 1
    session.flush()
    return added


def update_demo_names(session):
    """Rename only untouched seed identities and their generated demo snapshots."""
    from app.modules.awareness.records import ProgramRecord

    if os.environ.get("SAPO_DEMO") != "true":
        raise RuntimeError("Explicit demo mode required")
    installation = session.get(Installation, 1)
    organization = session.get(Organization, installation.organization_id) if installation else None
    if not organization or organization.slug != DEMO_SLUG:
        raise RuntimeError("Dedicated demo required")
    replacements = {}
    for number, name in enumerate(DEMO_NAMES, 1):
        old = f"Pessoa fictícia {number}"
        person = session.scalar(
            select(Employee).where(
                Employee.organization_id == organization.id,
                Employee.email == f"person{number}@example.test",
            )
        )
        if person and person.name == old:
            person.name = name
            person.revision += 1
            replacements[person.id] = (old, name)
    admin = session.scalar(
        select(User)
        .join(Membership)
        .where(
            Membership.organization_id == organization.id,
            User.email == "demo@example.test",
        )
    )
    if admin and admin.name == "Administrador de demonstração":
        admin.name = "Mariana Souza"
    for record in session.scalars(
        select(ProgramRecord).where(
            ProgramRecord.organization_id == organization.id,
        )
    ):
        rows = record.data.get("participants", [])
        changed = False
        updated = []
        for row in rows:
            replacement = replacements.get(row.get("employee_id"))
            if replacement and row.get("employee_name") == replacement[0]:
                row = {**row, "employee_name": replacement[1]}
                changed = True
            updated.append(row)
        if changed:
            record.data = {**record.data, "participants": updated}
            record.revision += 1
    session.flush()
    return len(replacements)


def main():
    # A second guard keeps this CLI away from the default company database.
    from app.core.config import settings

    if make_url(settings.database_url).database != "sapo_demo":
        raise RuntimeError("Demo CLI requires the dedicated sapo_demo database.")
    with SessionLocal.begin() as session:
        created = seed_demo(session, os.environ.get("SAPO_DEMO_PASSWORD"))
        update_demo_names(session)
        seed_program_demo(session)
        added = seed_campaign_examples(session)
    print("Fictitious demo created." if created else "Existing demo preserved.")
    print(f"Fictitious campaign examples added: {added}.")


if __name__ == "__main__":
    main()
