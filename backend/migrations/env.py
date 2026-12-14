from alembic import context

from app.core import models  # noqa: F401
from app.core.config import settings
from app.core.database import Base, engine

if context.is_offline_mode():
    context.configure(url=settings.database_url, target_metadata=Base.metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()
else:

    def run_online(connection):
        context.configure(connection=connection, target_metadata=Base.metadata)
        with context.begin_transaction():
            context.run_migrations()

    supplied_connection = context.config.attributes.get("connection")
    if supplied_connection is not None:
        run_online(supplied_connection)
    else:
        with engine.connect() as connection:
            run_online(connection)
