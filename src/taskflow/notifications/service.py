"""Бизнес-логика модуля «Уведомления и напоминания»."""


class NotificationsService:
    """Публичный интерфейс модуля."""

    def __init__(self, session) -> None:
        self.session = session
