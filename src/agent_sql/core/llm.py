from langchain_openai import ChatOpenAI

from agent_sql.core.settings import settings


def build_llm() -> ChatOpenAI:
    settings.validate_runtime_config()
    return ChatOpenAI(
        model=settings.openai_model,
        temperature=0,
        api_key=settings.openai_api_key,
    )
