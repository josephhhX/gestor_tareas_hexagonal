from typing import Protocol
from uuid import UUID

from domain.entities import Task


class TaskNotFoundError(LookupError):
    def __init__(self, task_id: UUID) -> None:
        self.task_id = task_id
        super().__init__("No se encontró la tarea.")


class TaskRepository(Protocol):
    def add(self, task: Task) -> None: ...

    def list_all(self) -> list[Task]: ...

    def get(self, task_id: UUID) -> Task: ...

    def update(self, task: Task) -> None: ...

    def delete(self, task_id: UUID) -> None: ...
