# Agente SQL Consultor

Proyecto base para un agente consultor SQL empresarial construido con LangChain, LangGraph, OpenAI y PostgreSQL.

Este repositorio ya queda organizado como esqueleto funcional para que otra persona pueda entrar, entender rapido donde vive cada parte del sistema y modificar agentes, restricciones, flujo, acceso a base de datos y puntos de integracion.

## Que vas a encontrar en este proyecto

Este proyecto contiene:

- Un esqueleto de agente SQL basado en grafo.
- Configuracion centralizada por variables de entorno.
- Conexion preparada para PostgreSQL con SQLAlchemy.
- Reglas para bloquear consultas peligrosas.
- Prompts separados para que sean faciles de ajustar.
- API minima para consumir el agente desde otro sistema.
- Scripts de apoyo y base para pruebas.

## Flujo del agente

El agente sigue esta secuencia:

1. Lista las tablas disponibles.
2. Selecciona las tablas candidatas segun la pregunta.
3. Consulta el esquema de esas tablas.
4. Genera una consulta SQL.
5. Valida que el SQL sea seguro y de solo lectura.
6. Ejecuta la consulta.
7. Redacta la respuesta final en lenguaje natural.

La definicion del flujo esta en [builder.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\builder.py).

## Mapa del proyecto

### Configuracion general

Archivo: [settings.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\core\settings.py)

Aqui encontraras:

- La clase central de configuracion del proyecto.
- El mapeo de variables del `.env`.
- La lectura de restricciones generales.
- La validacion de variables obligatorias de runtime.

Aqui se controla:

- nombre de la aplicacion
- entorno
- modelo OpenAI
- conexion a PostgreSQL
- tablas y esquemas permitidos
- limites de filas
- timeout de consultas
- activacion o no de chequeos de SQL

### Variables de entorno

Archivo real: [\.env](c:\Users\ACER\Documents\agente SQL\.env)

Archivo guia: [\.env.example](c:\Users\ACER\Documents\agente SQL\.env.example)

Aqui encontraras:

- credenciales
- configuracion del modelo
- configuracion de la base de datos
- restricciones generales del agente

Aqui se modifica:

- `OPENAI_API_KEY`
- `OPENAI_MODEL`
- `DATABASE_URL`
- `DB_SCHEMA_ALLOWLIST`
- `DB_TABLE_ALLOWLIST`
- `DB_QUERY_TIMEOUT_SECONDS`
- `DB_MAX_ROWS`
- `AGENT_REQUIRE_HUMAN_REVIEW`
- `AGENT_BLOCK_DML`
- `AGENT_BLOCK_DDL`
- `AGENT_ENABLE_QUERY_CHECKER`

### Modelos de entrada y salida

Archivo: [models.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\core\models.py)

Aqui encontraras:

- el modelo de entrada del agente
- el modelo de salida del agente

Este archivo se toca si:

- quieres cambiar el contrato del request
- quieres devolver mas campos
- quieres adaptar la respuesta para otro sistema

### Cliente LLM

Archivo: [llm.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\core\llm.py)

Aqui encontraras:

- la construccion del cliente de OpenAI para LangChain

Este archivo se toca si:

- cambias de modelo
- agregas parametros del modelo
- cambias de proveedor LLM en el futuro

### Conexion a PostgreSQL

Archivo: [connection.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\db\connection.py)

Aqui encontraras:

- la construccion del engine SQLAlchemy
- la funcion para probar conexion

Este archivo se toca si:

- necesitas ajustar pool de conexiones
- quieres agregar opciones de engine
- quieres cambiar parametros de conexion

### Toolkit SQL para LangChain

Archivo: [toolkit.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\db\toolkit.py)

Aqui encontraras:

- la creacion del objeto `SQLDatabase`
- las herramientas LangChain para SQL
- listado de tablas
- inspeccion de esquema
- ejecucion de query
- query checker

Este archivo es clave si otra persona necesita:

- cambiar como se descubre el esquema
- limitar tablas visibles al agente
- ajustar el toolkit SQL

### Donde esta el agente

Carpeta: [graph](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph)

Archivos clave:

- [state.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\state.py): define el estado compartido del grafo.
- [nodes.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\nodes.py): contiene la logica de cada etapa del agente.
- [builder.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\builder.py): arma y compila el grafo final.

Si alguien pregunta “donde esta el agente”, la respuesta principal es:

- la orquestacion esta en [builder.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\builder.py)
- la logica del agente esta en [nodes.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\nodes.py)

### Donde cambiar las tareas del agente

Archivo principal: [nodes.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\nodes.py)

Aqui encontraras nodos como:

- `list_tables_node`
- `select_tables_node`
- `inspect_schema_node`
- `generate_sql_node`
- `check_sql_node`
- `execute_sql_node`
- `answer_node`

Si quieres cambiar lo que el agente hace, este es el archivo mas importante.

### Donde cambiar el orden del flujo

Archivo: [builder.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\builder.py)

Aqui se modifica:

- el orden de los nodos
- la secuencia del agente
- posibles ramas futuras
- validaciones previas o aprobaciones humanas

### Donde estan las restricciones de preguntas y consultas

Archivo principal: [sql_safety.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\guards\sql_safety.py)

Aqui encontraras:

- bloqueo de DML
- bloqueo de DDL
- validacion de solo lectura
- aplicacion de timeout SQL

Si alguien necesita restringir mas al agente, este es uno de los primeros archivos a revisar.

Adicionalmente, las restricciones de acceso por tablas y esquemas estan en:

- [settings.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\core\settings.py)
- [\.env](c:\Users\ACER\Documents\agente SQL\.env)

### Donde estan los prompts del agente

Archivo: [sql_agent.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\prompts\sql_agent.py)

Aqui encontraras:

- prompt para descubrimiento de tablas
- prompt para generacion SQL
- prompt para responder al usuario

Este archivo se modifica si:

- quieres cambiar el comportamiento del agente
- quieres endurecer instrucciones
- quieres ajustar el tono de respuesta
- quieres agregar reglas de negocio

### Donde esta la API

Carpeta: [api](c:\Users\ACER\Documents\agente SQL\src\agent_sql\api)

Archivos:

- [app.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\api\app.py): define FastAPI y el endpoint principal.
- [__main__.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\api\__main__.py): arranque directo de la API.

Aqui se modifica si:

- se cambia el contrato HTTP
- se agregan endpoints
- se integra autenticacion
- se conecta con otro backend

### Donde estan los scripts manuales

Carpeta: [scripts](c:\Users\ACER\Documents\agente SQL\scripts)

Archivos:

- [test_db_connection.py](c:\Users\ACER\Documents\agente SQL\scripts\test_db_connection.py): prueba simple de conexion a PostgreSQL.
- [run_api.py](c:\Users\ACER\Documents\agente SQL\scripts\run_api.py): levanta la API localmente.

### Donde estan las pruebas

Carpeta: [tests](c:\Users\ACER\Documents\agente SQL\tests)

Archivo actual:

- [test_sql_safety.py](c:\Users\ACER\Documents\agente SQL\tests\test_sql_safety.py)

Aqui se agregan:

- pruebas unitarias del agente
- pruebas de guardas
- pruebas de integracion contra PostgreSQL

### Documentacion tecnica

Carpeta: [docs](c:\Users\ACER\Documents\agente SQL\docs)

Archivos:

- [setup.md](c:\Users\ACER\Documents\agente SQL\docs\setup.md): preparacion del entorno.
- [architecture.md](c:\Users\ACER\Documents\agente SQL\docs\architecture.md): resumen de la arquitectura base.

## Que debe modificar la persona que reciba el proyecto

Si va a adaptar el agente a otra base o a reglas del negocio, normalmente tendra que revisar:

1. [\.env](c:\Users\ACER\Documents\agente SQL\.env)
2. [settings.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\core\settings.py)
3. [sql_agent.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\prompts\sql_agent.py)
4. [nodes.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\nodes.py)
5. [builder.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\graph\builder.py)
6. [sql_safety.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\guards\sql_safety.py)
7. [toolkit.py](c:\Users\ACER\Documents\agente SQL\src\agent_sql\db\toolkit.py)

## Como levantarlo cuando el entorno este bien

1. Crear o recrear el entorno virtual.
2. Instalar dependencias.
3. Completar el archivo `.env`.
4. Probar conexion a base de datos.
5. Levantar la API.

Comandos esperados:

```powershell
pip install -e .[dev]
python .\scripts\test_db_connection.py
python .\scripts\run_api.py
```

## Estado actual

El proyecto ya no esta solo como carpetas vacias. Ahora queda entregable como base coherente:

- tiene estructura clara
- tiene flujo de agente definido
- tiene puntos de extension identificables
- tiene restricciones separadas
- tiene configuracion desacoplada en `.env`
- tiene API minima

## Importante

El entorno virtual actual de esta carpeta sigue apuntando a una instalacion de Python que no esta resolviendo bien en esta maquina. Por eso el codigo quedo preparado y ordenado, pero la validacion completa de ejecucion depende de recrear el `venv` correctamente antes de correr pruebas reales.
