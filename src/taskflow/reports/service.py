"""Бизнес-логика модуля «Отчётность и аналитика»."""


class ReportsService:
    """Публичный интерфейс модуля."""

    def __init__(self, session) -> None:
        self.session = session
