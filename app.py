from adapters.outbound.persistence.repository import DjangoTaskRepository
from application.use_cases import TaskService
from ports.inbound import TaskUseCases


def build_task_service() -> TaskUseCases:
    return TaskService(DjangoTaskRepository())
