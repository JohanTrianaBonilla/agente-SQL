import pytest

from agent_sql.guards.sql_safety import validate_read_only_sql


def test_validate_read_only_sql_accepts_select() -> None:
    assert validate_read_only_sql("SELECT * FROM clientes") == "SELECT * FROM clientes"


@pytest.mark.parametrize(
    "sql",
    [
        "DELETE FROM clientes",
        "UPDATE clientes SET activo = false",
        "DROP TABLE clientes",
        "INSERT INTO clientes(nombre) VALUES ('Ana')",
    ],
)
def test_validate_read_only_sql_blocks_mutations(sql: str) -> None:
    with pytest.raises(ValueError):
        validate_read_only_sql(sql)
