# Gestor de tareas

Proyecto Django con arquitectura hexagonal. La estructura de la aplicacion esta preparada para implementar la gestion de tareas.

## Instalacion y ejecucion

Desde la raiz del proyecto, en PowerShell:

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe manage.py migrate
    .\.venv\Scripts\python.exe manage.py runserver

Django inicia en http://127.0.0.1:8000/.

## Estructura

- domain: entidades y reglas del negocio.
- application: casos de uso.
- ports: interfaces de entrada y salida.
- adapters: implementaciones web y de persistencia.
- templates y static: recursos de la interfaz.
- app.py: punto de conexion entre casos de uso y adaptadores.
