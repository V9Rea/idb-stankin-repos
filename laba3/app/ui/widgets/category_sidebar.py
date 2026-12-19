"""Боковая панель категорий величин."""

from __future__ import annotations

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QListWidget, QListWidgetItem, QVBoxLayout, QWidget, QLabel

from app.domain.models import QuantityCategory


class CategorySidebar(QWidget):
    """Список категорий физических величин."""

    category_selected = pyqtSignal(str)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._list = QListWidget()
        self._list.currentItemChanged.connect(self._on_item_changed)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        title = QLabel("Категории")
        title.setObjectName("sectionLabel")
        layout.addWidget(title)
        layout.addWidget(self._list)

        self.setMinimumWidth(180)
        self.setMaximumWidth(240)

    def set_categories(self, categories: list[QuantityCategory], selected_key: str) -> None:
        self._list.blockSignals(True)
        self._list.clear()
        selected_row = 0
        for index, category in enumerate(categories):
            item = QListWidgetItem(category.title)
            item.setData(Qt.ItemDataRole.UserRole, category.key)
            self._list.addItem(item)
            if category.key == selected_key:
                selected_row = index
        self._list.setCurrentRow(selected_row)
        self._list.blockSignals(False)

    def _on_item_changed(self, current: QListWidgetItem | None, _previous: QListWidgetItem | None) -> None:
        if current is None:
            return
        key = current.data(Qt.ItemDataRole.UserRole)
        if key:
            self.category_selected.emit(str(key))
