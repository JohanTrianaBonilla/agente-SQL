from agent_sql.db.connection import ping_database


if __name__ == "__main__":
    ping_database()
    print("Conexion a PostgreSQL exitosa.")
