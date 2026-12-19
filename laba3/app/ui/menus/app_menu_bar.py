"""Построитель меню главного окна."""

from __future__ import annotations

from PyQt6.QtGui import QAction, QKeySequence
from PyQt6.QtWidgets import QMainWindow, QMenuBar


class AppMenuBarBuilder:
    """Создаёт меню File / Edit / View / Settings / Help."""

    def __init__(self, window: QMainWindow) -> None:
        self._window = window

    def build(self) -> QMenuBar:
        menu_bar = self._window.menuBar()

        file_menu = menu_bar.addMenu("&Файл")
        self.clear_action = QAction("Очистить", self._window)
        self.clear_action.setShortcut(QKeySequence("Ctrl+L"))
        self.exit_action = QAction("Выход", self._window)
        self.exit_action.setShortcut(QKeySequence.StandardKey.Quit)
        file_menu.addAction(self.clear_action)
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)

        edit_menu = menu_bar.addMenu("&Правка")
        self.convert_action = QAction("Конвертировать", self._window)
        self.convert_action.setShortcut(QKeySequence("Ctrl+Return"))
        self.swap_action = QAction("Поменять единицы", self._window)
        self.swap_action.setShortcut(QKeySequence("Ctrl+Shift+S"))
        edit_menu.addAction(self.convert_action)
        edit_menu.addAction(self.swap_action)

        view_menu = menu_bar.addMenu("&Вид")
        self.reset_layout_action = QAction("Сбросить размер окна", self._window)
        view_menu.addAction(self.reset_layout_action)

        settings_menu = menu_bar.addMenu("&Настройки")
        self.window_size_action = QAction("Размер окна…", self._window)
        settings_menu.addAction(self.window_size_action)

        help_menu = menu_bar.addMenu("&Справка")
        self.about_action = QAction("О программе…", self._window)
        help_menu.addAction(self.about_action)

        return menu_bar
