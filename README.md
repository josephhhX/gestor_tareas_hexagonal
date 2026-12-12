# Gestor de tareas con arquitectura hexagonal

TaskFlow es una aplicación web en español que permite registrar, listar, editar y eliminar tareas, y cambiar su estado entre pendiente y completada. Los datos se guardan en SQLite.

## Instalación y ejecución

Necesitas Git y Python. El proyecto se comprobó con Python 3.14.4. Desde la raíz del repositorio, ejecuta estos comandos en CMD o PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/). La base local se crea al ejecutar las migraciones.

## Demostración

1. Registra una tarea con título y descripción opcional.
2. Abre **Editar tarea** y guarda un cambio.
3. Pulsa **Completar** y comprueba que cambian el contador y el porcentaje de progreso. Usa los filtros para consultar las tareas por estado.
4. Pulsa **Marcar pendiente** para revertir el estado.
5. Recarga la página y verifica que se conservan los cambios. Pulsa **Eliminar** y confirma la acción.

El título es obligatorio y admite hasta 100 caracteres. La descripción admite hasta 500 caracteres.

## Arquitectura

| Ubicación | Responsabilidad |
| --- | --- |
| `domain/` | Entidad `Task` y validaciones del dominio. |
| `application/` | Casos de uso coordinados por `TaskService`. |
| `ports/` | Contratos de entrada `TaskUseCases` y de salida `TaskRepository`. |
| `adapters/inbound/web/` | Rutas y vistas Django que reciben las solicitudes. |
| `adapters/outbound/persistence/` | Implementaciones de persistencia con el ORM de Django y en memoria. |
| `templates/` y `static/` | Plantilla y recursos de la interfaz. |
| `app.py` | Conecta el servicio con el repositorio Django. |

[Diagrama de arquitectura](docs/arquitectura.md)

[Capturas e historial de Git](docs/evidencias/README.md)
