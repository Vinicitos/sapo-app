"""Read campaign templates as data; preview never writes records or creates people."""

import csv
import io
import unicodedata
from datetime import datetime

from pydantic import ValidationError

from app.modules.awareness.records import PHISHING_EVENTS, RecordWrite

METADATA = {
    "title": ("Título", "Title"), "date": ("Data", "Date"),
    "end_date": ("Data final", "End date"), "responsible": ("Responsável", "Owner"),
    "status": ("Status", "Status"), "completed_date": ("Data de conclusão", "Completion date"),
    "theme": ("Tema", "Theme"), "evidence": ("Evidência", "Evidence"),
}
HEADERS = {
    "email": ("E-mail", "Email"), "name": ("Nome", "Name"),
    "department": ("Setor", "Department"), "delivered": ("Entregues", "Delivered"),
    "opened": ("Abertos", "Opened"), "clicked": ("Clicados", "Clicked"),
    "qr_scanned": ("QR Code escaneado", "QR code scanned"), "replied": ("Respondidos", "Replied"),
    "attachment_opened": ("Anexo aberto", "Attachment opened"),
    "macro_enabled": ("Macro habilitada", "Macro enabled"),
    "data_submitted": ("Dados informados", "Data entered"),
    "reported": ("Reportados", "Reported"), "bounced": ("Falha de entrega", "Bounced"),
    "completed": ("Concluiu", "Completed"),
}
STATUSES = {
    "planned": ("Planejada", "Planned"), "in_progress": ("Em andamento", "In progress"),
    "blocked": ("Bloqueada", "Blocked"), "completed": ("Concluída", "Completed", "Done"),
    "archived": ("Arquivada", "Archived"),
}


def normalized(value):
    return "".join(c for c in unicodedata.normalize("NFKD", value.strip().casefold())
                   if not unicodedata.combining(c))


def aliases(columns):
    return {normalized(label): key for key, labels in columns.items() for label in (*labels, key)}


def unprotect(value):
    value = value.strip()
    return value[1:] if len(value) > 1 and value[0] == "'" and value[1] in "=+-@\t\r" else value


def preview_campaign(content, kind, people):
    errors = []

    def error(row, field, code):
        errors.append({"row": row, "field": field, "code": code})

    def result(data=None, participants=None):
        return {"valid": not errors, "errors": errors, "data": data,
                "participants": participants or []}

    if len(content.encode("utf-8")) > 1_048_576:
        error(1, "", "campaign_sheet_size")
        return result()
    text = content.lstrip("\ufeff")
    delimiter = ";" if ";" in text.partition("\n")[0] else ","
    try:
        rows = list(csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True))
    except csv.Error:
        error(1, "", "campaign_sheet_format")
        return result()
    if len(rows) < 13 or rows[0] != ["SAPO", kind, "1"]:
        error(1, "", "campaign_sheet_format")
        return result()
    fields = {}
    positions = {}
    metadata_aliases = aliases(METADATA)
    for number, row in enumerate(rows[2:10], 3):
        key = metadata_aliases.get(normalized(row[0])) if row else None
        if not key or key in fields or len(row) < 2:
            error(number, "", "campaign_sheet_format")
            continue
        fields[key] = unprotect(row[1])
        positions[key] = number
    if set(fields) != set(METADATA) or any(rows[10]):
        error(2, "", "campaign_sheet_format")
    keys = [aliases(HEADERS).get(normalized(header)) for header in rows[12]]
    event_keys = list(PHISHING_EVENTS) if kind == "phishing" else ["completed"]
    if len(keys) != len(set(keys)) or set(keys) != {"email", "name", "department", *event_keys}:
        error(13, "", "campaign_sheet_columns")
        return result()
    roster = {p["email"].strip().casefold(): p for p in people}
    participants = []
    preview = []
    participant_rows = []
    seen = set()
    total = 0
    for number, row in enumerate(rows[13:], 14):
        if not any(cell.strip() for cell in row):
            continue
        total += 1
        if total > 1000:
            error(number, "", "campaign_sheet_limit")
            break
        if len(row) != len(keys):
            error(number, "", "campaign_sheet_columns")
            continue
        cells = dict(zip(keys, row, strict=True))
        email = unprotect(cells["email"]).casefold()
        person = roster.get(email)
        if person is None:
            error(number, "email", "campaign_sheet_person")
            continue
        if email in seen:
            error(number, "email", "campaign_sheet_duplicate")
            continue
        seen.add(email)
        values = {}
        for key in event_keys:
            value = normalized(cells[key])
            if value in {"", "sem medicao", "not measured"}:
                values[key] = None
            elif value in {"sim", "yes", "true", "1", "concluiu", "completed"}:
                values[key] = True
            elif value in {"nao", "no", "false", "0", "nao concluiu", "not completed"}:
                values[key] = False
            else:
                error(number, key, "campaign_sheet_value")
        participants.append({"employee_id": person["id"], **values})
        preview.append({**person, **values})
        participant_rows.append(number)
    if not participants:
        error(14, "email", "campaign_sheet_empty")
    status = aliases(STATUSES).get(normalized(fields.get("status", "")))
    if not status:
        error(positions.get("status", 1), "status", "campaign_sheet_value")
    fields["status"] = status or "planned"
    for key in ["date", "end_date", "completed_date"]:
        value = fields.get(key, "")
        if not value:
            fields[key] = None
        else:
            for pattern in ["%Y-%m-%d", "%d/%m/%Y"]:
                try:
                    fields[key] = datetime.strptime(value, pattern).date().isoformat()
                    break
                except ValueError:
                    continue
            else:
                error(positions.get(key, 1), key, "campaign_sheet_date")
    if errors:
        return result(participants=preview)
    try:
        payload = RecordWrite(kind=kind, participants=participants, **fields)
    except ValidationError as exc:
        for failure in exc.errors():
            location = failure["loc"]
            if location and location[0] == "participants":
                error(participant_rows[location[1]], "participants", "record_events_invalid")
            else:
                key = location[0] if location else "date"
                error(positions.get(key, 1), key, "campaign_sheet_value")
        return result(participants=preview)
    return result(payload.model_dump(mode="json"), preview)
