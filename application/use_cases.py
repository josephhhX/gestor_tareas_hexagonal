from dataclasses import replace
from uuid import UUID, uuid4

from domain.entities import Task
from ports.inbound import TaskUseCases
from ports.outbound import TaskRepository


class TaskService(TaskUseCases):
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def create(self, title: str, description: str = "") -> Task:
        task = Task(id=uuid4(), title=title, description=description)
        self.repository.add(task)
        return task

    def list_all(self) -> list[Task]:
        return self.repository.list_all()

    def get(self, task_id: UUID) -> Task:
        return self.repository.get(task_id)

    def update(self, task_id: UUID, title: str, description: str = "") -> Task:
        task = replace(self.get(task_id), title=title, description=description)
        self.repository.update(task)
        return task

    def set_completed(self, task_id: UUID, completed: bool) -> Task:
        task = replace(self.get(task_id), completed=completed)
        self.repository.update(task)
        return task

    def delete(self, task_id: UUID) -> None:
        self.repository.delete(task_id)
