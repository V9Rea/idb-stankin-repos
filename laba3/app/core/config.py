"""Конфигурация приложения и пути."""

from pathlib import Path

from app.core.constants import APP_NAME, APP_ORGANIZATION


class AppConfig:
    """Статическая конфигурация окружения приложения."""

    @staticmethod
    def project_root() -> Path:
        return Path(__file__).resolve().parents[2]

    @staticmethod
    def design_dir() -> Path:
        return AppConfig.project_root() / "design"

    @staticmethod
    def organization() -> str:
        return APP_ORGANIZATION

    @staticmethod
    def application_name() -> str:
        return APP_NAME
