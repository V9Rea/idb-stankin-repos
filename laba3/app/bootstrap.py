"""Инициализация Qt-приложения и глобальная обработка исключений."""

from __future__ import annotations

import sys
import traceback

from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import QApplication, QMessageBox

from app.core.config import AppConfig
from app.core.constants import APP_NAME, APP_VERSION
from app.ui.main_window import MainWindow
from app.ui.styles import APP_STYLESHEET


def _apply_light_palette(application: QApplication) -> None:
    """Фиксирует светлую палитру, чтобы системная тёмная тема не делала текст невидимым."""
    palette = QPalette()
    window = QColor("#F5F6F8")
    base = QColor("#FFFFFF")
    text = QColor("#111827")
    highlight = QColor("#1D4ED8")
    highlighted_text = QColor("#FFFFFF")
    button = QColor("#E5E7EB")

    palette.setColor(QPalette.ColorRole.Window, window)
    palette.setColor(QPalette.ColorRole.WindowText, text)
    palette.setColor(QPalette.ColorRole.Base, base)
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor("#F3F4F6"))
    palette.setColor(QPalette.ColorRole.Text, text)
    palette.setColor(QPalette.ColorRole.Button, button)
    palette.setColor(QPalette.ColorRole.ButtonText, text)
    palette.setColor(QPalette.ColorRole.BrightText, highlighted_text)
    palette.setColor(QPalette.ColorRole.Highlight, highlight)
    palette.setColor(QPalette.ColorRole.HighlightedText, highlighted_text)
    palette.setColor(QPalette.ColorRole.ToolTipBase, base)
    palette.setColor(QPalette.ColorRole.ToolTipText, text)
    palette.setColor(QPalette.ColorRole.PlaceholderText, QColor("#6B7280"))
    application.setPalette(palette)


def _install_exception_hook(app: QApplication) -> None:
    """Перехватывает необработанные исключения и не даёт приложению аварийно завершиться."""

    def handle_exception(exc_type, exc_value, exc_traceback) -> None:
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_traceback)
            return

        details = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
        print(details, file=sys.stderr)

        window = app.activeWindow()
        QMessageBox.critical(
            window,
            "Необработанная ошибка",
            f"Произошла ошибка, но приложение продолжит работу.\n\n{exc_value}",
        )

    sys.excepthook = handle_exception


def create_application(argv: list[str] | None = None) -> QApplication:
    application = QApplication(argv if argv is not None else sys.argv)
    application.setOrganizationName(AppConfig.organization())
    application.setApplicationName(AppConfig.application_name())
    application.setApplicationVersion(APP_VERSION)
    application.setStyle("Fusion")
    _apply_light_palette(application)
    application.setStyleSheet(APP_STYLESHEET)
    _install_exception_hook(application)
    return application


def run() -> int:
    app = create_application()
    window = MainWindow()
    window.show()
    window.setWindowTitle(f"{APP_NAME} v{APP_VERSION}")
    return app.exec()
