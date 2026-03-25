from fastapi import FastAPI

from agent_sql.core.models import SQLAgentRequest, SQLAgentResponse
from agent_sql.core.settings import settings
from agent_sql.graph.builder import build_sql_agent_graph

app = FastAPI(title=settings.app_name)
graph = build_sql_agent_graph()


@app.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/query", response_model=SQLAgentResponse)
def query_agent(payload: SQLAgentRequest) -> SQLAgentResponse:
    result = graph.invoke({"question": payload.question})
    return SQLAgentResponse(
        question=payload.question,
        answer=result.get("answer", ""),
        generated_sql=result.get("generated_sql", ""),
        checked_sql=result.get("checked_sql", ""),
        rows=result.get("query_result", []),
        inspected_tables=result.get("candidate_tables", []),
    )
