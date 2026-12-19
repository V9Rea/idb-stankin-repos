"""Диалог «О программе»."""

from __future__ import annotations

from PyQt6.QtWidgets import QDialog, QDialogButtonBox, QLabel, QVBoxLayout, QWidget

from app.core.constants import APP_NAME, APP_VERSION


class AboutDialog(QDialog):
    """Краткая информация о приложении."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("О программе")
        self.setModal(True)
        self.setMinimumWidth(360)

        title = QLabel(APP_NAME)
        title.setObjectName("titleLabel")

        body = QLabel(
            f"Версия {APP_VERSION}\n"
            "Конвертер единиц физических величин.\n"
            "Архитектура: Presentation → Services → Domain.\n"
            "Лабораторная работа (PyQt)."
        )
        body.setWordWrap(True)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok)
        buttons.accepted.connect(self.accept)

        layout = QVBoxLayout(self)
        layout.addWidget(title)
        layout.addWidget(body)
        layout.addWidget(buttons)
