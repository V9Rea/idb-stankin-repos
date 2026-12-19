"""Presenter главного окна: связывает UI и сервисы."""

from __future__ import annotations

from typing import Protocol

from app.core.exceptions import AppError, SettingsError
from app.domain.models import ConversionResult, QuantityCategory
from app.services.conversion_service import ConversionService
from app.services.settings_service import SettingsService, WindowSettings


class MainView(Protocol):
    """Контракт представления для presenter."""

    def set_categories(self, categories: list[QuantityCategory], selected_key: str) -> None: ...

    def set_units(self, category: QuantityCategory) -> None: ...

    def show_result(self, result: ConversionResult) -> None: ...

    def clear_result(self) -> None: ...

    def show_error(self, message: str) -> None: ...

    def show_info(self, message: str) -> None: ...

    def apply_window_settings(self, settings: WindowSettings) -> None: ...

    def current_window_size(self) -> tuple[int, int]: ...


class MainPresenter:
    """Управляет сценариями главного окна без знания виджетов Qt."""

    def __init__(
        self,
        view: MainView,
        conversion_service: ConversionService,
        settings_service: SettingsService,
    ) -> None:
        self._view = view
        self._conversion = conversion_service
        self._settings = settings_service
        self._current_category_key = conversion_service.default_category_key()

    def initialize(self) -> None:
        try:
            window = self._settings.load_window_settings()
            self._view.apply_window_settings(window)

            categories = self._conversion.categories()
            selected = self._settings.load_last_category(self._conversion.default_category_key())
            if selected not in {category.key for category in categories}:
                selected = self._conversion.default_category_key()

            self._current_category_key = selected
            self._view.set_categories(categories, selected)
            self._view.set_units(self._conversion.get_category(selected))
        except AppError as error:
            self._view.show_error(error.message)
        except Exception as error:
            self._view.show_error(f"Ошибка инициализации: {error}")

    def on_category_changed(self, category_key: str) -> None:
        try:
            self._current_category_key = category_key
            category = self._conversion.get_category(category_key)
            self._view.set_units(category)
            self._view.clear_result()
            self._settings.save_last_category(category_key)
        except AppError as error:
            self._view.show_error(error.message)
        except Exception as error:
            self._view.show_error(f"Не удалось сменить категорию: {error}")

    def on_convert(self, value_text: str, from_unit_code: str, to_unit_code: str) -> None:
        try:
            result = self._conversion.convert(
                category_key=self._current_category_key,
                value_text=value_text,
                from_unit_code=from_unit_code,
                to_unit_code=to_unit_code,
            )
            self._view.show_result(result)
        except AppError as error:
            self._view.clear_result()
            self._view.show_error(error.message)
        except Exception as error:
            self._view.clear_result()
            self._view.show_error(f"Ошибка конвертации: {error}")

    def on_clear(self) -> None:
        self._view.clear_result()

    def on_save_window_settings(self, settings: WindowSettings) -> None:
        try:
            self._settings.save_window_settings(settings)
            self._view.apply_window_settings(settings)
            self._view.show_info("Размер окна сохранён")
        except SettingsError as error:
            self._view.show_error(error.message)
        except Exception as error:
            self._view.show_error(f"Не удалось сохранить настройки: {error}")

    def persist_current_size_if_needed(self) -> None:
        try:
            current = self._settings.load_window_settings()
            if not current.remember_size:
                return
            width, height = self._view.current_window_size()
            self._settings.save_window_settings(
                WindowSettings(width=width, height=height, remember_size=True)
            )
        except Exception:
            # При закрытии не показываем диалоги — тихо игнорируем сбой записи.
            pass

    def load_window_settings(self) -> WindowSettings:
        return self._settings.load_window_settings()
