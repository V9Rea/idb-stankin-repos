"""Ядро приложения: конфигурация, константы, исключения."""

from app.core.exceptions import (
    AppError,
    ConversionError,
    InvalidValueError,
    UnitNotFoundError,
    SettingsError,
)

__all__ = [
    "AppError",
    "ConversionError",
    "InvalidValueError",
    "UnitNotFoundError",
    "SettingsError",
]
