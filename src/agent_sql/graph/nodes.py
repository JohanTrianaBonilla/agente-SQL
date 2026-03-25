import json

from pydantic import BaseModel, Field

from langchain_core.prompts import ChatPromptTemplate

from agent_sql.core.llm import build_llm
from agent_sql.core.settings import settings
from agent_sql.db.connection import build_engine
from agent_sql.db.toolkit import build_sql_tools
from agent_sql.graph.state import SQLAgentState
from agent_sql.guards.sql_safety import (
    apply_statement_timeout_sql,
    to_text_clause,
    validate_read_only_sql,
)
from agent_sql.prompts.sql_agent import ANSWER_PROMPT, DISCOVERY_PROMPT, SQL_GENERATION_PROMPT


class TableSelection(BaseModel):
    table_names: list[str] = Field(default_factory=list)


def list_tables_node(state: SQLAgentState) -> SQLAgentState:
    tools = build_sql_tools()
    raw_tables = tools["list_tables"].invoke("")
    available_tables = [item.strip() for item in raw_tables.split(",") if item.strip()]
    return {"available_tables": available_tables}


def select_tables_node(state: SQLAgentState) -> SQLAgentState:
    llm = build_llm().with_structured_output(TableSelection)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", DISCOVERY_PROMPT),
            (
                "human",
                "Pregunta del usuario: {question}\nTablas disponibles: {table_names}",
            ),
        ]
    )
    response = llm.invoke(
        prompt.format_messages(
            question=state["question"],
            table_names=", ".join(state.get("available_tables", [])),
        )
    )
    candidate_tables = response.table_names or state.get("available_tables", [])[:5]
    return {"candidate_tables": candidate_tables}


def inspect_schema_node(state: SQLAgentState) -> SQLAgentState:
    tools = build_sql_tools()
    candidate_tables = state.get("candidate_tables") or state.get("available_tables", [])
    if not candidate_tables:
        return {"schema_context": ""}

    schema_context = tools["get_schema"].invoke(", ".join(candidate_tables))
    return {"schema_context": schema_context}


def generate_sql_node(state: SQLAgentState) -> SQLAgentState:
    llm = build_llm()
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SQL_GENERATION_PROMPT),
            (
                "human",
                "Genera la consulta SQL para responder la pregunta del usuario.",
            ),
        ]
    )
    response = llm.invoke(
        prompt.format_messages(
            question=state["question"],
            table_names=", ".join(state.get("candidate_tables", [])),
            schema_context=state.get("schema_context", ""),
            max_rows=settings.db_max_rows,
        )
    )
    generated_sql = response.content if isinstance(response.content, str) else str(response.content)
    return {"generated_sql": generated_sql.strip()}


def check_sql_node(state: SQLAgentState) -> SQLAgentState:
    sql = validate_read_only_sql(state["generated_sql"])
    if not settings.agent_enable_query_checker:
        return {"checked_sql": sql}

    tools = build_sql_tools()
    checked = tools["check_query"].invoke(sql)
    checked_sql = checked if isinstance(checked, str) else str(checked)
    checked_sql = validate_read_only_sql(checked_sql)
    return {"checked_sql": checked_sql}


def execute_sql_node(state: SQLAgentState) -> SQLAgentState:
    engine = build_engine()
    checked_sql = state["checked_sql"]

    with engine.begin() as connection:
        connection.execute(to_text_clause(apply_statement_timeout_sql(settings.db_query_timeout_seconds)))
        result = connection.execute(to_text_clause(checked_sql))
        rows = [dict(row._mapping) for row in result.fetchmany(settings.db_max_rows)]

    return {"query_result": rows}


def answer_node(state: SQLAgentState) -> SQLAgentState:
    llm = build_llm()
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", ANSWER_PROMPT),
            ("human", "Redacta la respuesta final para el usuario."),
        ]
    )
    response = llm.invoke(
        prompt.format_messages(
            question=state["question"],
            sql=state.get("checked_sql", ""),
            rows=json.dumps(state.get("query_result", []), ensure_ascii=True, default=str),
        )
    )
    answer = response.content if isinstance(response.content, str) else str(response.content)
    return {"answer": answer.strip()}
