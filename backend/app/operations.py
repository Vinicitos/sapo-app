"""Local operator commands. Passwords are read from a terminal, never command arguments."""

import argparse
import getpass
import re

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, delete, select
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from app.core.config import settings
from app.modules.auth.models import Credential, Installation, LoginSession
from app.modules.auth.services import password_hash
from app.modules.users.models import Membership, User


def recover_admin(session, password, email=None):
    if not 12 <= len(password) <= 128:
        raise ValueError("A senha deve ter de 12 a 128 caracteres / Password: 12–128 characters")
    installation = session.get(Installation, 1)
    if not installation:
        raise ValueError("Configure a empresa primeiro / Set up the company first")
    query = (
        select(Credential)
        .join(User, User.id == Credential.user_id)
        .join(Membership, Membership.user_id == User.id)
        .where(
            Membership.organization_id == installation.organization_id, Membership.role == "admin"
        )
        .with_for_update()
    )
    if email:
        query = query.where(User.email == email.strip().lower())
    credentials = session.scalars(query).all()
    if len(credentials) != 1:
        raise ValueError("Informe o e-mail de um administrador / Specify one administrator email")
    credential = credentials[0]
    credential.password_hash = password_hash(password)
    credential.failures = 0
    credential.locked_until = 0
    session.execute(delete(LoginSession))
    session.commit()


def prepare_restored(engine):
    """Only called on a new staging database by the restore command."""
    config = Config("alembic.ini")
    with engine.connect() as connection:
        config.attributes["connection"] = connection
        command.upgrade(config, "head")
        command.check(config)
    with Session(engine) as session:
        installation = session.get(Installation, 1)
        if installation and not session.scalar(
            select(Credential.user_id)
            .join(Membership, Membership.user_id == Credential.user_id)
            .where(
                Membership.organization_id == installation.organization_id,
                Membership.role == "admin",
            )
        ):
            raise ValueError("Backup sem administrador / Backup has no administrator")
        session.execute(delete(LoginSession))
        session.commit()


def main():
    parser = argparse.ArgumentParser(description="SAPO local operations")
    sub = parser.add_subparsers(dest="operation", required=True)
    recover = sub.add_parser("recover-admin")
    recover.add_argument("--email")
    restore = sub.add_parser("prepare-restored")
    restore.add_argument("database")
    args = parser.parse_args()
    url = make_url(settings.database_url)
    if args.operation == "prepare-restored":
        if not re.fullmatch(r"sapo_restore_[a-f0-9]{32}", args.database):
            parser.error("Only a newly created SAPO staging database is accepted")
        url = url.set(database=args.database)
    engine = create_engine(url)
    try:
        if args.operation == "recover-admin":
            password = getpass.getpass("Nova senha / New password: ")
            if password != getpass.getpass("Confirme / Confirm: "):
                raise ValueError("As senhas diferem / Passwords do not match")
            with Session(engine) as session:
                recover_admin(session, password, args.email)
            print("Senha atualizada; sessões encerradas / Password updated; sessions revoked")
        else:
            prepare_restored(engine)
            print("Backup validado; sessões removidas / Backup validated; sessions removed")
    except ValueError as error:
        parser.exit(1, str(error) + "\n")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
