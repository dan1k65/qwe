"""Исключения модуля «Уведомления и напоминания»."""


class DeliveryError(Exception):
    pass

class TemplateNotFoundError(Exception):
    pass

class InvalidScheduleError(Exception):
    pass
