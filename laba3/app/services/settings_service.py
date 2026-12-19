"""Сервис хранения пользовательских настроек."""

from __future__ import annotations

from dataclasses import dataclass

from PyQt6.QtCore import QSettings

from app.core.config import AppConfig
from app.core.constants import (
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    MAX_WINDOW_HEIGHT,
    MAX_WINDOW_WIDTH,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
    SETTINGS_GROUP_WINDOW,
    SETTINGS_KEY_CATEGORY,
    SETTINGS_KEY_HEIGHT,
    SETTINGS_KEY_REMEMBER,
    SETTINGS_KEY_WIDTH,
)
from app.core.exceptions import SettingsError


@dataclass(frozen=True)
class WindowSettings:
    """Параметры размера главного окна."""

    width: int
    height: int
    remember_size: bool = True


class SettingsService:
    """Чтение и запись настроек через QSettings."""

    def __init__(self, settings: QSettings | None = None) -> None:
        self._settings = settings or QSettings(
            AppConfig.organization(),
            AppConfig.application_name(),
        )

    def load_window_settings(self) -> WindowSettings:
        try:
            self._settings.beginGroup(SETTINGS_GROUP_WINDOW)
            width = int(self._settings.value(SETTINGS_KEY_WIDTH, DEFAULT_WINDOW_WIDTH))
            height = int(self._settings.value(SETTINGS_KEY_HEIGHT, DEFAULT_WINDOW_HEIGHT))
            remember = self._settings.value(SETTINGS_KEY_REMEMBER, True, type=bool)
            self._settings.endGroup()
            return WindowSettings(
                width=self._clamp(width, MIN_WINDOW_WIDTH, MAX_WINDOW_WIDTH),
                height=self._clamp(height, MIN_WINDOW_HEIGHT, MAX_WINDOW_HEIGHT),
                remember_size=bool(remember),
            )
        except Exception as error:
            raise SettingsError(f"Не удалось загрузить настройки окна: {error}") from error

    def save_window_settings(self, window: WindowSettings) -> None:
        try:
            self._settings.beginGroup(SETTINGS_GROUP_WINDOW)
            self._settings.setValue(
                SETTINGS_KEY_WIDTH,
                self._clamp(window.width, MIN_WINDOW_WIDTH, MAX_WINDOW_WIDTH),
            )
            self._settings.setValue(
                SETTINGS_KEY_HEIGHT,
                self._clamp(window.height, MIN_WINDOW_HEIGHT, MAX_WINDOW_HEIGHT),
            )
            self._settings.setValue(SETTINGS_KEY_REMEMBER, window.remember_size)
            self._settings.endGroup()
            self._settings.sync()
        except Exception as error:
            raise SettingsError(f"Не удалось сохранить настройки окна: {error}") from error

    def load_last_category(self, default_key: str) -> str:
        try:
            value = self._settings.value(SETTINGS_KEY_CATEGORY, default_key)
            return str(value) if value else default_key
        except Exception:
            return default_key

    def save_last_category(self, category_key: str) -> None:
        try:
            self._settings.setValue(SETTINGS_KEY_CATEGORY, category_key)
            self._settings.sync()
        except Exception as error:
            raise SettingsError(f"Не удалось сохранить категорию: {error}") from error

    @staticmethod
    def _clamp(value: int, minimum: int, maximum: int) -> int:
        return max(minimum, min(maximum, value))
