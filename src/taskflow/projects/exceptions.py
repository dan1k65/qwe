"""Исключения модуля «Управление проектами и задачами»."""


class ProjectNotFoundError(Exception):
    pass

class TaskNotFoundError(Exception):
    pass

class AccessDeniedError(Exception):
    pass

class InvalidStatusTransitionError(Exception):
    pass
