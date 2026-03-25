from pydantic import BaseModel, Field


class SQLAgentRequest(BaseModel):
    question: str = Field(..., min_length=3, description="Pregunta del usuario sobre la base de datos.")


class SQLAgentResponse(BaseModel):
    question: str
    answer: str
    generated_sql: str
    checked_sql: str
    rows: list[dict]
    inspected_tables: list[str]
