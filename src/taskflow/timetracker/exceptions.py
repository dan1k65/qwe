"""Исключения модуля «Трекинг времени»."""


class TimerAlreadyRunningError(Exception):
    pass

class TimerNotRunningError(Exception):
    pass

class InvalidTimeRangeError(Exception):
    pass

class TaskNotFoundError(Exception):
    pass
