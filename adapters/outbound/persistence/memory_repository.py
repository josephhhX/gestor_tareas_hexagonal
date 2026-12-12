from uuid import UUID

from domain.entities import Task
from ports.outbound import TaskNotFoundError, TaskRepository


class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._tasks: dict[UUID, Task] = {}

    def add(self, task: Task) -> None:
        self._tasks[task.id] = task

    def list_all(self) -> list[Task]:
        return list(self._tasks.values())

    def get(self, task_id: UUID) -> Task:
        try:
            return self._tasks[task_id]
        except KeyError:
            raise TaskNotFoundError(task_id) from None

    def update(self, task: Task) -> None:
        self.get(task.id)
        self._tasks[task.id] = task

    def delete(self, task_id: UUID) -> None:
        self.get(task_id)
        del self._tasks[task_id]
