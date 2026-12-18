"""Бизнес-логика модуля «Управление проектами и задачами»."""


class ProjectsService:
    """Публичный интерфейс модуля."""

    def __init__(self, session) -> None:
        self.session = session
