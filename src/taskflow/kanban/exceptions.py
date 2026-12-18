"""Исключения модуля «Канбан-доски»."""


class BoardNotFoundError(Exception):
    pass

class WipLimitExceededError(Exception):
    pass

class InvalidMoveError(Exception):
    pass
