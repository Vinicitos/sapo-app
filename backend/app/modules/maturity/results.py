"""Explicit company approval; source-v1 remains a reference, not an official policy."""

import hashlib
import json
from decimal import Decimal, localcontext
from fractions import Fraction
from importlib.resources import files

from fastapi import HTTPException
from sqlalchemy import select

from app.modules.auth.models import Installation
from app.modules.maturity.models import Domain, Framework, Question
from app.modules.maturity.policy import BAND_CODES, BINARY, DRAFT_BANDS, LEVELS, POLICY_VERSION
from app.modules.maturity.result_models import LocalPolicy, MaturityResult
from app.modules.maturity.services import read_assessment, scoped_assessment
from app.modules.maturity.wording import WORDING_VERSION, question_wording


def digest(value):
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    ).hexdigest()


def proposal(session):
    framework = session.scalar(
        select(Framework).where(Framework.version == "source-v1", Framework.status == "reference")
    )
    if not framework:
        raise HTTPException(409, "Catálogo indisponível para revisão.")
    reference = json.loads(
        files("app.modules.maturity").joinpath("catalog.json").read_text(encoding="utf-8")
    )
    domains = []
    for original in reference["domains"]:
        domain = session.scalar(
            select(Domain).where(
                Domain.framework_id == framework.id, Domain.name == original["name"]
            )
        )
        if not domain:
            raise HTTPException(409, "O catálogo mudou. Revise a metodologia.")
        questions = session.scalars(
            select(Question).where(Question.domain_id == domain.id).order_by(Question.id)
        ).all()
        if len(questions) != len(original["questions"]):
            raise HTTPException(409, "O catálogo mudou. Revise a metodologia.")
        scales = []
        for question, source in zip(questions, original["questions"], strict=True):
            if any(
                getattr(question, key) != source.get(key)
                for key in ("code", "text", "description", "response_options", "source")
            ):
                raise HTTPException(409, "O catálogo mudou. Revise a metodologia.")
            scale = BINARY if question.response_options == ["Sim", "Não"] else LEVELS
            scales.append(
                {
                    "id": question.id,
                    "code": question.code,
                    "text": question_wording(question, framework.version)["text"],
                    "scale": scale,
                }
            )
        domains.append(
            {
                "id": domain.id,
                "name": domain.name,
                "questions": scales,
                "maximum": sum(max(q["scale"].values()) for q in scales),
                "band_limits": list(DRAFT_BANDS[domain.name]),
            }
        )
    rules = {
        "engine": "local-sum-v1",
        "wording_version": WORDING_VERSION,
        "proposal_version": POLICY_VERSION,
        "framework_version": framework.version,
        "source_sha256": reference["source_sha256"],
        "missing": "no_result",
        "not_applicable": "unsupported",
        "band_codes": list(BAND_CODES),
        "domains": domains,
    }
    return {"framework_id": framework.id, "hash": digest(rules), "rules": rules}


def policy_read(policy):
    return {
        "id": policy.id,
        "framework_id": policy.framework_id,
        "version": policy.version,
        "hash": policy.digest,
        "rules": policy.rules,
        "approved_at": policy.approved_at,
        "approved_by": policy.approved_by,
    }


def policy_list(session, organization_id):
    return [
        policy_read(p)
        for p in session.scalars(
            select(LocalPolicy)
            .where(LocalPolicy.organization_id == organization_id)
            .order_by(LocalPolicy.id.desc())
        )
    ]


def approve(session, organization_id, user_id, payload):
    session.scalar(
        select(Installation)
        .where(Installation.id == 1, Installation.organization_id == organization_id)
        .with_for_update()
    )
    candidate = proposal(session)
    if candidate["hash"] != payload.proposal_hash:
        raise HTTPException(409, "A proposta mudou. Revise novamente.")
    rules = {**candidate["rules"], "overall_method": payload.overall_method}
    fingerprint = digest(rules)
    existing = session.scalar(
        select(LocalPolicy).where(
            LocalPolicy.organization_id == organization_id,
            LocalPolicy.framework_id == candidate["framework_id"],
            LocalPolicy.digest == fingerprint,
        )
    )
    if existing:
        return policy_read(existing)
    policy = LocalPolicy(
        organization_id=organization_id,
        framework_id=candidate["framework_id"],
        version=f"local-{POLICY_VERSION}-{fingerprint[:12]}",
        digest=fingerprint,
        rules=rules,
        approved_by=user_id,
    )
    session.add(policy)
    session.commit()
    return policy_read(policy)


def decimal_string(value):
    with localcontext() as context:
        context.prec = 28
        return str(Decimal(value.numerator) / value.denominator)


def calculate(rules, inputs):
    if rules["engine"] != "local-sum-v1":
        raise ValueError("Unknown calculation engine")
    answers = {a["question_id"]: a["value"] for a in inputs["answers"]}
    results = []
    for domain in rules["domains"]:
        numerator = 0
        for question in domain["questions"]:
            value = answers.get(question["id"])
            if value not in question["scale"]:
                raise ValueError("Missing or invalid answer")
            numerator += question["scale"][value]
        maximum = domain["maximum"]
        value = Fraction(numerator * 5, maximum)
        band = next(
            code
            for code, upper in zip(rules["band_codes"], domain["band_limits"], strict=True)
            if numerator <= upper
        )
        results.append(
            {
                "id": domain["id"],
                "name": domain["name"],
                "numerator": numerator,
                "maximum": maximum,
                "answered": len(domain["questions"]),
                "total": len(domain["questions"]),
                "score": decimal_string(value),
                "band": band,
            }
        )
    method = rules["overall_method"]
    if method == "none":
        overall = None
    elif method == "equal_domains":
        overall = sum(
            (Fraction(d["numerator"] * 5, d["maximum"]) for d in results), Fraction()
        ) / len(results)
    elif method == "by_points":
        overall = Fraction(
            sum(d["numerator"] for d in results) * 5, sum(d["maximum"] for d in results)
        )
    else:
        raise ValueError("Unknown aggregation")
    return {
        "domains": results,
        "overall_method": method,
        "overall": None
        if overall is None
        else {
            "score": decimal_string(overall),
            "numerator": overall.numerator,
            "denominator": overall.denominator,
        },
        "overall_band": None,
    }


def result_read(session, organization_id, assessment_id):
    scoped_assessment(session, organization_id, assessment_id)
    record = session.get(MaturityResult, assessment_id)
    if not record:
        return None
    policy = session.get(LocalPolicy, record.policy_id)
    if (
        policy.organization_id != organization_id
        or digest(policy.rules) != policy.digest
        or digest({"inputs": record.inputs, "result": record.result, "policy_hash": policy.digest})
        != record.digest
    ):
        raise HTTPException(409, "A integridade do resultado precisa ser verificada.")
    return {
        "assessment_id": record.assessment_id,
        "assessment_revision": record.assessment_revision,
        "policy": policy_read(policy),
        "result": record.result,
        "hash": record.digest,
        "completed_at": record.completed_at,
        "completed_by": record.completed_by,
    }


def complete(session, organization_id, assessment_id, user_id, payload):
    assessment = scoped_assessment(session, organization_id, assessment_id)
    session.refresh(assessment, with_for_update=True)
    if assessment.status == "completed":
        existing = session.get(MaturityResult, assessment_id)
        if (
            existing
            and existing.policy_id == payload.policy_id
            and existing.assessment_revision == payload.revision
        ):
            return result_read(session, organization_id, assessment_id)
        raise HTTPException(409, "O resultado já foi preservado.")
    if assessment.status != "awaiting_review" or assessment.revision != payload.revision:
        raise HTTPException(409, "Envie a avaliação para revisão e recarregue os dados.")
    policy = session.scalar(
        select(LocalPolicy).where(
            LocalPolicy.id == payload.policy_id,
            LocalPolicy.organization_id == organization_id,
            LocalPolicy.framework_id == assessment.framework_id,
        )
    )
    if not policy or digest(policy.rules) != policy.digest:
        raise HTTPException(422, "Selecione uma política local aprovada para esta avaliação.")
    current = read_assessment(session, organization_id, assessment_id)
    inputs = {
        "framework_version": current["framework"].version,
        "revision": current["revision"],
        "answers": [
            {"question_id": q["id"], "value": q["value"], "evidence": q["evidence"]}
            for d in current["domains"]
            for q in d["questions"]
        ],
        "notes": [{"domain_id": d["id"], "text": d["note"]} for d in current["domains"]],
    }
    try:
        result = calculate(policy.rules, inputs)
    except ValueError:
        raise HTTPException(422, "Revise as respostas antes de calcular o resultado.") from None
    session.add(
        MaturityResult(
            assessment_id=assessment_id,
            policy_id=policy.id,
            assessment_revision=assessment.revision,
            inputs=inputs,
            result=result,
            digest=digest({"inputs": inputs, "result": result, "policy_hash": policy.digest}),
            completed_by=user_id,
        )
    )
    assessment.status = "completed"
    assessment.revision += 1
    session.commit()
    return result_read(session, organization_id, assessment_id)
