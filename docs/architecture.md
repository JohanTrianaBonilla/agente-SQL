# Arquitectura Base

## Flujo del agente

El agente sigue la idea central del ejemplo oficial de LangGraph para SQL:

1. Listar tablas disponibles.
2. Elegir tablas candidatas segun la pregunta.
3. Inspeccionar el esquema de esas tablas.
4. Generar SQL.
5. Validar y revisar SQL.
6. Ejecutar consulta.
7. Redactar respuesta final.

## Modulos clave

- `core`: configuracion, modelos y construccion del LLM.
- `db`: conexion SQLAlchemy y toolkit SQL.
- `guards`: reglas de seguridad para impedir DML y DDL.
- `graph`: estado, nodos y compilacion del grafo LangGraph.
- `api`: exposicion HTTP para integracion.
- `prompts`: instrucciones del agente.

## Puntos que otra persona puede modificar

- Tablas y esquemas permitidos en `.env`.
- Prompt del agente en `src/agent_sql/prompts/sql_agent.py`.
- Reglas de seguridad en `src/agent_sql/guards/sql_safety.py`.
- Secuencia del flujo en `src/agent_sql/graph/builder.py`.
- Logica de nodos en `src/agent_sql/graph/nodes.py`.

## Estado del proyecto

Este codigo esta preparado como esqueleto coherente para desarrollo empresarial.
Puede requerir ajustes menores de compatibilidad segun la version exacta de LangChain, LangGraph o la base de datos real.
