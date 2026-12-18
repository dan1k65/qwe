"""Бизнес-логика модуля «Трекинг времени»."""


class TimetrackerService:
    """Публичный интерфейс модуля."""

    def __init__(self, session) -> None:
        self.session = session
