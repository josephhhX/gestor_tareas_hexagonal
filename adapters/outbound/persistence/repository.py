from uuid import UUID

from domain.entities import Task
from ports.outbound import TaskNotFoundError, TaskRepository

from .models import TaskRecord


class DjangoTaskRepository(TaskRepository):
    def add(self, task: Task) -> None:
        TaskRecord.objects.create(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
        )

    def list_all(self) -> list[Task]:
        return [self._to_entity(record) for record in TaskRecord.objects.all()]

    def get(self, task_id: UUID) -> Task:
        try:
            record = TaskRecord.objects.get(pk=task_id)
        except TaskRecord.DoesNotExist:
            raise TaskNotFoundError(task_id) from None
        return self._to_entity(record)

    def update(self, task: Task) -> None:
        updated = TaskRecord.objects.filter(pk=task.id).update(
            title=task.title,
            description=task.description,
            completed=task.completed,
        )
        if not updated:
            raise TaskNotFoundError(task.id)

    def delete(self, task_id: UUID) -> None:
        deleted, _ = TaskRecord.objects.filter(pk=task_id).delete()
        if not deleted:
            raise TaskNotFoundError(task_id)

    @staticmethod
    def _to_entity(record: TaskRecord) -> Task:
        return Task(
            id=record.id,
            title=record.title,
            description=record.description,
            completed=record.completed,
        )
