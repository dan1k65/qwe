"""Исключения модуля «Аутентификация и пользователи»."""


class InvalidCredentialsError(Exception):
    pass

class UserAlreadyExistsError(Exception):
    pass

class TokenExpiredError(Exception):
    pass

class PermissionDeniedError(Exception):
    pass
