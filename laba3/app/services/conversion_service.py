"""Сервис конвертации единиц."""

from __future__ import annotations

from app.core.exceptions import InvalidValueError
from app.domain.conversion_engine import ConversionEngine
from app.domain.models import ConversionRequest, ConversionResult, QuantityCategory
from app.domain.quantity_catalog import QuantityCatalog


class ConversionService:
    """Фасад доменной логики конвертации для UI-слоя."""

    def __init__(
        self,
        catalog: QuantityCatalog | None = None,
        engine: ConversionEngine | None = None,
    ) -> None:
        self._catalog = catalog or QuantityCatalog()
        self._engine = engine or ConversionEngine()

    def categories(self) -> list[QuantityCategory]:
        return self._catalog.all_categories()

    def get_category(self, key: str) -> QuantityCategory:
        return self._catalog.get_category(key)

    def default_category_key(self) -> str:
        return self._catalog.default_category_key()

    def convert(
        self,
        category_key: str,
        value_text: str,
        from_unit_code: str,
        to_unit_code: str,
    ) -> ConversionResult:
        value = self._parse_value(value_text)
        category = self._catalog.get_category(category_key)
        request = ConversionRequest(
            category_key=category_key,
            value=value,
            from_unit_code=from_unit_code,
            to_unit_code=to_unit_code,
        )
        return self._engine.convert(category, request)

    @staticmethod
    def _parse_value(value_text: str) -> float:
        normalized = value_text.strip().replace(",", ".")
        if not normalized:
            raise InvalidValueError("Введите числовое значение")
        try:
            return float(normalized)
        except ValueError as error:
            raise InvalidValueError("Значение должно быть числом") from error
