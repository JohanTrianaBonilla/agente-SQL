from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from agent_sql.core.settings import settings


def build_engine() -> Engine:
    settings.validate_runtime_config()
    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
    )


def ping_database() -> None:
    engine = build_engine()
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
