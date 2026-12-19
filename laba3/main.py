"""Точка входа конвертера единиц физических величин."""

from __future__ import annotations

import sys
from pathlib import Path

# Обеспечивает импорт пакета app при запуске main.py напрямую.
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> int:
    try:
        from app.bootstrap import run

        return run()
    except Exception as error:
        try:
            from PyQt6.QtWidgets import QApplication, QMessageBox

            app = QApplication.instance() or QApplication(sys.argv)
            QMessageBox.critical(None, "Критическая ошибка", f"Не удалось запустить приложение:\n{error}")
            return 1
        except Exception:
            print(f"Не удалось запустить приложение: {error}", file=sys.stderr)
            return 1


if __name__ == "__main__":
    sys.exit(main())
