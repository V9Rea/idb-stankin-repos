"""Движок конвертации единиц измерения."""

from __future__ import annotations

from app.core.exceptions import InvalidValueError, UnitNotFoundError
from app.domain.models import ConversionRequest, ConversionResult, QuantityCategory, Unit


class ConversionEngine:
    """Преобразует значение из одной единицы в другую внутри категории."""

    def convert(self, category: QuantityCategory, request: ConversionRequest) -> ConversionResult:
        self._validate_request(request)

        from_unit = category.find_unit(request.from_unit_code)
        to_unit = category.find_unit(request.to_unit_code)

        if from_unit is None:
            raise UnitNotFoundError(f"Единица не найдена: {request.from_unit_code}")
        if to_unit is None:
            raise UnitNotFoundError(f"Единица не найдена: {request.to_unit_code}")

        base_value = from_unit.to_base(request.value)
        result_value = to_unit.from_base(base_value)

        return ConversionResult(
            value=result_value,
            from_unit=from_unit,
            to_unit=to_unit,
            category_title=category.title,
        )

    def swap(self, category: QuantityCategory, request: ConversionRequest) -> ConversionResult:
        swapped = ConversionRequest(
            category_key=request.category_key,
            value=request.value,
            from_unit_code=request.to_unit_code,
            to_unit_code=request.from_unit_code,
        )
        return self.convert(category, swapped)

    @staticmethod
    def _validate_request(request: ConversionRequest) -> None:
        if request.value != request.value:  # NaN
            raise InvalidValueError("Значение не является числом")
        if abs(request.value) == float("inf"):
            raise InvalidValueError("Значение не может быть бесконечностью")
