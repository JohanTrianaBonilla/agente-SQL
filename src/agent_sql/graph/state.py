from typing import NotRequired, TypedDict


class SQLAgentState(TypedDict):
    question: str
    available_tables: NotRequired[list[str]]
    candidate_tables: NotRequired[list[str]]
    schema_context: NotRequired[str]
    generated_sql: NotRequired[str]
    checked_sql: NotRequired[str]
    query_result: NotRequired[list[dict]]
    answer: NotRequired[str]
