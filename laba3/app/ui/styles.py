"""Глобальные стили приложения."""

APP_STYLESHEET = """
QWidget {
    color: #111827;
    background-color: transparent;
}

QMainWindow, QDialog, QWidget#centralWidget {
    background-color: #F5F6F8;
    color: #111827;
    font-family: 'Segoe UI', 'Inter', sans-serif;
    font-size: 13px;
}

QLabel {
    color: #111827;
    background-color: transparent;
}

QMenuBar {
    background-color: #FFFFFF;
    color: #111827;
    border-bottom: 1px solid #E5E7EB;
    padding: 4px 8px;
}

QMenuBar::item {
    color: #111827;
    padding: 6px 10px;
    border-radius: 4px;
    background-color: transparent;
}

QMenuBar::item:selected {
    background-color: #DBEAFE;
    color: #1E3A8A;
}

QMenu {
    background-color: #FFFFFF;
    color: #111827;
    border: 1px solid #E5E7EB;
    padding: 4px;
}

QMenu::item {
    color: #111827;
    padding: 6px 24px 6px 12px;
    border-radius: 4px;
}

QMenu::item:selected {
    background-color: #DBEAFE;
    color: #1E3A8A;
}

QListWidget {
    background-color: #FFFFFF;
    color: #111827;
    border: 1px solid #E5E7EB;
    border-radius: 8px;
    padding: 6px;
    outline: none;
}

QListWidget::item {
    color: #111827;
    background-color: #FFFFFF;
    padding: 10px 12px;
    border-radius: 6px;
    margin: 2px 0;
}

QListWidget::item:selected {
    background-color: #1D4ED8;
    color: #FFFFFF;
}

QListWidget::item:selected:!active {
    background-color: #1D4ED8;
    color: #FFFFFF;
}

QListWidget::item:hover:!selected {
    background-color: #DBEAFE;
    color: #1E3A8A;
}

QLineEdit, QComboBox, QSpinBox {
    background-color: #FFFFFF;
    color: #111827;
    border: 1px solid #D1D5DB;
    border-radius: 8px;
    padding: 8px 10px;
    min-height: 20px;
    selection-background-color: #2563EB;
    selection-color: #FFFFFF;
}

QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
    border: 1px solid #2563EB;
}

QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    color: #111827;
    selection-background-color: #1D4ED8;
    selection-color: #FFFFFF;
    border: 1px solid #D1D5DB;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QPushButton {
    background-color: #E5E7EB;
    color: #111827;
    border: none;
    border-radius: 8px;
    padding: 10px 16px;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #D1D5DB;
    color: #111827;
}

QPushButton#primaryButton {
    background-color: #1D4ED8;
    color: #FFFFFF;
}

QPushButton#primaryButton:hover {
    background-color: #1E40AF;
    color: #FFFFFF;
}

QPushButton#secondaryButton {
    background-color: #FFFFFF;
    color: #111827;
    border: 1px solid #D1D5DB;
}

QPushButton#secondaryButton:hover {
    background-color: #F3F4F6;
    color: #111827;
}

QFrame#resultCard, QFrame#contentCard {
    background-color: #FFFFFF;
    color: #111827;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
}

QLabel#titleLabel {
    font-size: 22px;
    font-weight: 700;
    color: #111827;
}

QLabel#sectionLabel {
    font-size: 13px;
    font-weight: 600;
    color: #374151;
}

QLabel#resultValueLabel {
    font-size: 28px;
    font-weight: 700;
    color: #1E40AF;
}

QStatusBar {
    background-color: #FFFFFF;
    color: #111827;
    border-top: 1px solid #E5E7EB;
}

QStatusBar QLabel {
    color: #111827;
}

QMessageBox {
    background-color: #FFFFFF;
    color: #111827;
}

QMessageBox QLabel {
    color: #111827;
}

QCheckBox {
    color: #111827;
    spacing: 8px;
}

QCheckBox::indicator {
    width: 16px;
    height: 16px;
}

QFormLayout QLabel, QDialog QLabel {
    color: #111827;
}
"""
