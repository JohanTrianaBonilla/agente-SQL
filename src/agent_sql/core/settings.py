from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="agente-sql-consultor", alias="APP_NAME")
    app_env: str = Field(default="dev", alias="APP_ENV")
    app_debug: bool = Field(default=True, alias="APP_DEBUG")

    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")
    openai_model: str = Field(default="gpt-4.1-mini", alias="OPENAI_MODEL")

    langsmith_api_key: str = Field(default="", alias="LANGSMITH_API_KEY")
    langsmith_tracing: bool = Field(default=True, alias="LANGSMITH_TRACING")
    langsmith_project: str = Field(default="agente-sql-consultor", alias="LANGSMITH_PROJECT")

    database_url: str = Field(default="", alias="DATABASE_URL")
    db_schema_allowlist: str = Field(default="public", alias="DB_SCHEMA_ALLOWLIST")
    db_table_allowlist: str = Field(default="", alias="DB_TABLE_ALLOWLIST")
    db_query_timeout_seconds: int = Field(default=30, alias="DB_QUERY_TIMEOUT_SECONDS")
    db_max_rows: int = Field(default=200, alias="DB_MAX_ROWS")

    agent_require_human_review: bool = Field(default=False, alias="AGENT_REQUIRE_HUMAN_REVIEW")
    agent_block_dml: bool = Field(default=True, alias="AGENT_BLOCK_DML")
    agent_block_ddl: bool = Field(default=True, alias="AGENT_BLOCK_DDL")
    agent_enable_query_checker: bool = Field(default=True, alias="AGENT_ENABLE_QUERY_CHECKER")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        populate_by_name=True,
        extra="ignore",
    )

    @property
    def schema_allowlist(self) -> list[str]:
        return [item.strip() for item in self.db_schema_allowlist.split(",") if item.strip()]

    @property
    def table_allowlist(self) -> list[str]:
        return [item.strip() for item in self.db_table_allowlist.split(",") if item.strip()]

    def validate_runtime_config(self) -> None:
        missing_values: list[str] = []

        if not self.openai_api_key:
            missing_values.append("OPENAI_API_KEY")

        if not self.database_url:
            missing_values.append("DATABASE_URL")

        if missing_values:
            raise ValueError(
                "Faltan variables obligatorias en el entorno: "
                + ", ".join(missing_values)
            )


settings = Settings()
