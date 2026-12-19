"""Главное окно приложения."""

from __future__ import annotations

from PyQt6.QtGui import QCloseEvent
from PyQt6.QtWidgets import QHBoxLayout, QMainWindow, QMessageBox, QWidget

from app.core.constants import (
    APP_NAME,
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
)
from app.domain.models import ConversionResult, QuantityCategory
from app.presentation.main_presenter import MainPresenter
from app.services.conversion_service import ConversionService
from app.services.settings_service import SettingsService, WindowSettings
from app.ui.dialogs.about_dialog import AboutDialog
from app.ui.dialogs.settings_dialog import SettingsDialog
from app.ui.menus.app_menu_bar import AppMenuBarBuilder
from app.ui.widgets.category_sidebar import CategorySidebar
from app.ui.widgets.converter_panel import ConverterPanel


class MainWindow(QMainWindow):
    """Главное окно: View в архитектуре MVP."""

    def __init__(
        self,
        conversion_service: ConversionService | None = None,
        settings_service: SettingsService | None = None,
    ) -> None:
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.setMinimumSize(MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)
        self.resize(DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT)

        self._sidebar = CategorySidebar()
        self._panel = ConverterPanel()

        central = QWidget()
        layout = QHBoxLayout(central)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(16)
        layout.addWidget(self._sidebar)
        layout.addWidget(self._panel, stretch=1)
        self.setCentralWidget(central)
        self.statusBar().showMessage("Готово")

        self._menu = AppMenuBarBuilder(self)
        self._menu.build()

        self._presenter = MainPresenter(
            view=self,
            conversion_service=conversion_service or ConversionService(),
            settings_service=settings_service or SettingsService(),
        )

        self._connect_signals()
        self._presenter.initialize()
        self._panel.focus_value()

    def _connect_signals(self) -> None:
        self._sidebar.category_selected.connect(self._presenter.on_category_changed)
        self._panel.convert_requested.connect(self._presenter.on_convert)
        self._panel.clear_requested.connect(self._presenter.on_clear)
        self._panel.swap_requested.connect(self._on_swap_units)

        self._menu.clear_action.triggered.connect(self._presenter.on_clear)
        self._menu.exit_action.triggered.connect(self.close)
        self._menu.convert_action.triggered.connect(self._trigger_convert)
        self._menu.swap_action.triggered.connect(self._panel.swap_units)
        self._menu.reset_layout_action.triggered.connect(self._reset_layout)
        self._menu.window_size_action.triggered.connect(self._open_settings)
        self._menu.about_action.triggered.connect(self._open_about)

    def set_categories(self, categories: list[QuantityCategory], selected_key: str) -> None:
        self._sidebar.set_categories(categories, selected_key)

    def set_units(self, category: QuantityCategory) -> None:
        self._panel.set_category(category)

    def show_result(self, result: ConversionResult) -> None:
        self._panel.show_result(result)
        self.statusBar().showMessage(f"Результат: {result.formatted()}")

    def clear_result(self) -> None:
        self._panel.clear_result()
        self.statusBar().showMessage("Очищено")

    def show_error(self, message: str) -> None:
        self.statusBar().showMessage(f"Ошибка: {message}")
        QMessageBox.warning(self, "Ошибка", message)

    def show_info(self, message: str) -> None:
        self.statusBar().showMessage(message)
        QMessageBox.information(self, "Информация", message)

    def apply_window_settings(self, settings: WindowSettings) -> None:
        self.resize(settings.width, settings.height)

    def current_window_size(self) -> tuple[int, int]:
        size = self.size()
        return size.width(), size.height()

    def closeEvent(self, event: QCloseEvent) -> None:  # noqa: N802
        try:
            self._presenter.persist_current_size_if_needed()
        except Exception:
            pass
        super().closeEvent(event)

    def _trigger_convert(self) -> None:
        self._presenter.on_convert(
            self._panel.value_text(),
            self._panel.from_unit_code(),
            self._panel.to_unit_code(),
        )

    def _on_swap_units(self) -> None:
        if self._panel.value_text().strip():
            self._trigger_convert()

    def _reset_layout(self) -> None:
        self._presenter.on_save_window_settings(
            WindowSettings(
                width=DEFAULT_WINDOW_WIDTH,
                height=DEFAULT_WINDOW_HEIGHT,
                remember_size=True,
            )
        )

    def _open_settings(self) -> None:
        try:
            current = self._presenter.load_window_settings()
            dialog = SettingsDialog(current, self)
            if dialog.exec():
                self._presenter.on_save_window_settings(dialog.result_settings())
        except Exception as error:
            self.show_error(f"Не удалось открыть настройки: {error}")

    def _open_about(self) -> None:
        try:
            AboutDialog(self).exec()
        except Exception as error:
            self.show_error(f"Не удалось открыть справку: {error}")
