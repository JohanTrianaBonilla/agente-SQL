# Setup Inicial

## 1. Recrear el entorno virtual

El `venv` actual apunta a un ejecutable de Python que no esta resolviendo bien. Lo recomendable es eliminarlo y recrearlo con tu instalacion local real de Python 3.11.

En PowerShell:

```powershell
Remove-Item -Recurse -Force .\venv
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

## 2. Instalar dependencias

```powershell
pip install -e .[dev]
```

## 3. Preparar variables

```powershell
Copy-Item .env.example .env
```

Luego completa:

- `OPENAI_API_KEY`
- `DATABASE_URL`
- `LANGSMITH_API_KEY`

## 4. Probar conexion

Cuando tengas la base lista:

```powershell
python .\scripts\test_db_connection.py
```

## 5. Si no te entregan base de datos

Podemos levantar un PostgreSQL local o en Docker y cargar una base demo pequena para construir el agente y validar el flujo completo.
