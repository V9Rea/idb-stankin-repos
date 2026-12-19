"""Диалог настройки размера окна."""

from __future__ import annotations

from PyQt6.QtWidgets import (
    QCheckBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from app.core.constants import (
    MAX_WINDOW_HEIGHT,
    MAX_WINDOW_WIDTH,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
    WINDOW_PRESETS,
)
from app.services.settings_service import WindowSettings


class SettingsDialog(QDialog):
    """Настройка размеров главного окна."""

    def __init__(self, current: WindowSettings, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Размер окна")
        self.setModal(True)
        self.setMinimumWidth(420)

        self._width_spin = QSpinBox()
        self._width_spin.setRange(MIN_WINDOW_WIDTH, MAX_WINDOW_WIDTH)
        self._width_spin.setValue(current.width)

        self._height_spin = QSpinBox()
        self._height_spin.setRange(MIN_WINDOW_HEIGHT, MAX_WINDOW_HEIGHT)
        self._height_spin.setValue(current.height)

        self._remember_check = QCheckBox("Запоминать размер окна")
        self._remember_check.setChecked(current.remember_size)

        form = QFormLayout()
        form.addRow("Ширина", self._width_spin)
        form.addRow("Высота", self._height_spin)

        presets = QHBoxLayout()
        for name, (width, height) in WINDOW_PRESETS.items():
            button = QPushButton(name)
            button.setObjectName("secondaryButton")
            button.clicked.connect(lambda _checked=False, w=width, h=height: self._apply_preset(w, h))
            presets.addWidget(button)
        presets.addStretch()

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Cancel | QDialogButtonBox.StandardButton.Ok
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        root = QVBoxLayout(self)
        root.setSpacing(14)
        caption = QLabel("Выберите размер окна или пресет")
        caption.setObjectName("sectionLabel")
        root.addWidget(caption)
        root.addLayout(form)
        root.addLayout(presets)
        root.addWidget(self._remember_check)
        root.addWidget(buttons)

    def result_settings(self) -> WindowSettings:
        return WindowSettings(
            width=self._width_spin.value(),
            height=self._height_spin.value(),
            remember_size=self._remember_check.isChecked(),
        )

    def _apply_preset(self, width: int, height: int) -> None:
        self._width_spin.setValue(width)
        self._height_spin.setValue(height)
