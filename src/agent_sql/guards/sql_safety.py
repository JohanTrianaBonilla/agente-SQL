import re

from sqlalchemy import text

from agent_sql.core.settings import settings


BLOCKED_DML_PATTERN = re.compile(
    r"\b(INSERT|UPDATE|DELETE|MERGE|UPSERT|COPY)\b",
    re.IGNORECASE,
)
BLOCKED_DDL_PATTERN = re.compile(
    r"\b(CREATE|ALTER|DROP|TRUNCATE|RENAME|GRANT|REVOKE)\b",
    re.IGNORECASE,
)


def validate_read_only_sql(sql: str) -> str:
    normalized_sql = sql.strip().rstrip(";")
    if not normalized_sql:
        raise ValueError("La consulta SQL generada esta vacia.")

    if settings.agent_block_dml and BLOCKED_DML_PATTERN.search(normalized_sql):
        raise ValueError("La consulta contiene operaciones DML bloqueadas.")

    if settings.agent_block_ddl and BLOCKED_DDL_PATTERN.search(normalized_sql):
        raise ValueError("La consulta contiene operaciones DDL bloqueadas.")

    if not normalized_sql.upper().startswith(("SELECT", "WITH")):
        raise ValueError("Solo se permiten consultas de lectura SELECT o WITH.")

    return normalized_sql


def apply_statement_timeout_sql(timeout_seconds: int) -> str:
    timeout_ms = max(timeout_seconds, 1) * 1000
    return f"SET statement_timeout = {timeout_ms}"


def to_text_clause(sql: str):
    return text(sql)
