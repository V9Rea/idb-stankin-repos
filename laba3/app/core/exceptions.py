"""Иерархия доменных и прикладных исключений."""


class AppError(Exception):
    """Базовое исключение приложения."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class ConversionError(AppError):
    """Ошибка преобразования единиц."""


class InvalidValueError(ConversionError):
    """Некорректное числовое значение для конвертации."""


class UnitNotFoundError(ConversionError):
    """Единица измерения не найдена в каталоге."""


class CategoryNotFoundError(ConversionError):
    """Категория величины не найдена."""


class SettingsError(AppError):
    """Ошибка чтения или записи настроек."""
