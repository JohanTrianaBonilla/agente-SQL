from langgraph.graph import END, START, StateGraph

from agent_sql.graph.nodes import (
    answer_node,
    check_sql_node,
    execute_sql_node,
    generate_sql_node,
    inspect_schema_node,
    list_tables_node,
    select_tables_node,
)
from agent_sql.graph.state import SQLAgentState


def build_sql_agent_graph():
    graph = StateGraph(SQLAgentState)

    graph.add_node("list_tables", list_tables_node)
    graph.add_node("select_tables", select_tables_node)
    graph.add_node("inspect_schema", inspect_schema_node)
    graph.add_node("generate_sql", generate_sql_node)
    graph.add_node("check_sql", check_sql_node)
    graph.add_node("execute_sql", execute_sql_node)
    graph.add_node("answer", answer_node)

    graph.add_edge(START, "list_tables")
    graph.add_edge("list_tables", "select_tables")
    graph.add_edge("select_tables", "inspect_schema")
    graph.add_edge("inspect_schema", "generate_sql")
    graph.add_edge("generate_sql", "check_sql")
    graph.add_edge("check_sql", "execute_sql")
    graph.add_edge("execute_sql", "answer")
    graph.add_edge("answer", END)

    return graph.compile()
