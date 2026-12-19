"""Панель ввода и отображения результата конвертации."""

from __future__ import annotations

from PyQt6.QtCore import pyqtSignal, Qt
from PyQt6.QtWidgets import (
    QComboBox,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.domain.models import ConversionResult, QuantityCategory


class ConverterPanel(QWidget):
    """Рабочая область конвертера."""

    convert_requested = pyqtSignal(str, str, str)
    clear_requested = pyqtSignal()
    swap_requested = pyqtSignal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)

        self._title = QLabel("Длина")
        self._title.setObjectName("titleLabel")

        self._value_edit = QLineEdit()
        self._value_edit.setPlaceholderText("Введите значение, например 1.0")
        self._value_edit.returnPressed.connect(self._emit_convert)

        self._from_combo = QComboBox()
        self._to_combo = QComboBox()

        self._convert_button = QPushButton("Конвертировать")
        self._convert_button.setObjectName("primaryButton")
        self._convert_button.clicked.connect(self._emit_convert)

        self._swap_button = QPushButton("⇄")
        self._swap_button.setObjectName("secondaryButton")
        self._swap_button.setToolTip("Поменять единицы местами")
        self._swap_button.clicked.connect(self.swap_units)

        self._clear_button = QPushButton("Очистить")
        self._clear_button.setObjectName("secondaryButton")
        self._clear_button.clicked.connect(self.clear_requested.emit)

        self._result_label = QLabel("—")
        self._result_label.setObjectName("resultValueLabel")
        self._result_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        self._details_label = QLabel("Результат появится здесь")
        self._details_label.setObjectName("sectionLabel")

        form = QFormLayout()
        form.setSpacing(12)
        form.addRow("Значение", self._value_edit)
        form.addRow("Из", self._from_combo)

        units_row = QHBoxLayout()
        units_row.addWidget(self._to_combo, stretch=1)
        units_row.addWidget(self._swap_button)
        form.addRow("В", units_row)

        buttons = QHBoxLayout()
        buttons.addWidget(self._convert_button)
        buttons.addWidget(self._clear_button)
        buttons.addStretch()

        result_card = QFrame()
        result_card.setObjectName("resultCard")
        result_layout = QVBoxLayout(result_card)
        result_caption = QLabel("Результат")
        result_caption.setObjectName("sectionLabel")
        result_layout.addWidget(result_caption)
        result_layout.addWidget(self._result_label)
        result_layout.addWidget(self._details_label)

        content = QFrame()
        content.setObjectName("contentCard")
        content_layout = QVBoxLayout(content)
        content_layout.setSpacing(16)
        content_layout.addWidget(self._title)
        content_layout.addLayout(form)
        content_layout.addLayout(buttons)
        content_layout.addWidget(result_card)
        content_layout.addStretch()

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.addWidget(content)

    def set_category(self, category: QuantityCategory) -> None:
        self._title.setText(category.title)
        self._from_combo.blockSignals(True)
        self._to_combo.blockSignals(True)
        self._from_combo.clear()
        self._to_combo.clear()
        for unit in category.units:
            label = f"{unit.name} ({unit.symbol})"
            self._from_combo.addItem(label, unit.code)
            self._to_combo.addItem(label, unit.code)
        if self._to_combo.count() > 1:
            self._to_combo.setCurrentIndex(1)
        self._from_combo.blockSignals(False)
        self._to_combo.blockSignals(False)

    def show_result(self, result: ConversionResult) -> None:
        self._result_label.setText(result.formatted())
        self._details_label.setText(
            f"{result.from_unit.name} → {result.to_unit.name} · {result.category_title}"
        )

    def clear_result(self) -> None:
        self._result_label.setText("—")
        self._details_label.setText("Результат появится здесь")
        self._value_edit.clear()

    def value_text(self) -> str:
        return self._value_edit.text()

    def from_unit_code(self) -> str:
        return str(self._from_combo.currentData() or "")

    def to_unit_code(self) -> str:
        return str(self._to_combo.currentData() or "")

    def focus_value(self) -> None:
        self._value_edit.setFocus()

    def swap_units(self) -> None:
        from_index = self._from_combo.currentIndex()
        to_index = self._to_combo.currentIndex()
        self._from_combo.setCurrentIndex(to_index)
        self._to_combo.setCurrentIndex(from_index)
        self.swap_requested.emit()

    def _emit_convert(self) -> None:
        self.convert_requested.emit(
            self.value_text(),
            self.from_unit_code(),
            self.to_unit_code(),
        )
