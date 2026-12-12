from dataclasses import dataclass
from uuid import UUID


class InvalidTaskError(ValueError):
    """Los datos de la tarea no cumplen las reglas del dominio."""


@dataclass(frozen=True)
class Task:
    id: UUID
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.title, str) or not self.title.strip():
            raise InvalidTaskError("El título es obligatorio.")
        title = self.title.strip()
        if len(title) > 100:
            raise InvalidTaskError("El título admite hasta 100 caracteres.")
        if not isinstance(self.description, str):
            raise InvalidTaskError("La descripción debe ser texto.")
        description = self.description.strip()
        if len(description) > 500:
            raise InvalidTaskError("La descripción admite hasta 500 caracteres.")
        object.__setattr__(self, "title", title)
        object.__setattr__(self, "description", description)
