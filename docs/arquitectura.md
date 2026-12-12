# Arquitectura hexagonal del gestor de tareas

```mermaid
flowchart LR
    User["Usuario en el navegador"]
    subgraph App["Gestor de tareas"]
        direction LR
        Web["Adaptador de entrada<br/>Rutas, vistas y plantillas Django"]
        In["Puerto de entrada<br/>TaskUseCases"]
        Service["Casos de uso<br/>TaskService"]
        Domain["Dominio<br/>Task y sus validaciones"]
        Out["Puerto de salida<br/>TaskRepository"]
        Repo["Adaptador de salida<br/>DjangoTaskRepository y TaskRecord"]
        Compose["Composición<br/>app.py"]
    end
    DB[("SQLite")]
    User --> Web
    Web --> In
    In --> Service
    Service --> Domain
    Service --> Out
    Out -. "contrato de persistencia" .-> Repo
    Repo --> DB
    Compose -. "inyecta repositorio" .-> Service
    Compose -.-> Repo
```

Al registrar una tarea, la vista Django pasa los datos al caso de uso. El servicio construye una entidad `Task`, que valida el título y la descripción. El repositorio convierte la entidad en un registro del ORM y lo guarda en SQLite. La vista redirige al listado, que consulta las tareas a través del mismo servicio.

El dominio y los casos de uso funcionan con Python puro. El servicio depende del contrato `TaskRepository`, por lo que se puede comprobar con el repositorio en memoria. En la aplicación web, `app.py` inyecta el repositorio de Django.
