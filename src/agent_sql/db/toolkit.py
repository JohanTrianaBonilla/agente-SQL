from typing import Any

from langchain_community.tools.sql_database.tool import (
    InfoSQLDatabaseTool,
    ListSQLDatabaseTool,
    QuerySQLCheckerTool,
    QuerySQLDatabaseTool,
)
from langchain_community.utilities import SQLDatabase

from agent_sql.core.llm import build_llm
from agent_sql.core.settings import settings


def build_sql_database() -> SQLDatabase:
    include_tables = settings.table_allowlist or None
    schema = settings.schema_allowlist[0] if settings.schema_allowlist else None
    return SQLDatabase.from_uri(
        settings.database_url,
        schema=schema,
        include_tables=include_tables,
        view_support=True,
    )


def build_sql_tools() -> dict[str, Any]:
    db = build_sql_database()
    llm = build_llm()

    return {
        "db": db,
        "list_tables": ListSQLDatabaseTool(db=db),
        "get_schema": InfoSQLDatabaseTool(db=db),
        "run_query": QuerySQLDatabaseTool(db=db),
        "check_query": QuerySQLCheckerTool(db=db, llm=llm),
    }
