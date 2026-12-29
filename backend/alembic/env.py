import logging

from alembic import context

from app.core.config import Settings
from app.core.db import Base, get_engine

# Importurile inregistreaza modelele SQLAlchemy in Base.metadata.
from app.modules.identity import models as identity_models
from app.modules.marketplace import models as marketplace_models
from app.modules.shopping import models as shopping_models

logging.basicConfig(level=logging.INFO)
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    context.configure(
        url=Settings().database_url,
        target_metadata=target_metadata,
        literal_binds=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    with get_engine().connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
