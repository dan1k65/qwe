"""Бизнес-логика модуля «Аутентификация и пользователи»."""


class AuthService:
    """Публичный интерфейс модуля."""

    def __init__(self, session) -> None:
        self.session = session
