"""Исключения модуля «Отчётность и аналитика»."""


class ReportGenerationError(Exception):
    pass

class InvalidPeriodError(Exception):
    pass

class UnsupportedFormatError(Exception):
    pass
