"""Бизнес-логика модуля «Канбан-доски»."""


class KanbanService:
    """Публичный интерфейс модуля."""

    def __init__(self, session) -> None:
        self.session = session
