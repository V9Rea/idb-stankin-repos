"""Доменные модели единиц измерения и запросов конвертации."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Callable


class ConversionKind(Enum):
    """Способ преобразования единицы к базовой."""

    LINEAR = auto()
    TEMPERATURE = auto()


@dataclass(frozen=True)
class Unit:
    """Единица измерения."""

    code: str
    name: str
    symbol: str
    to_base: Callable[[float], float]
    from_base: Callable[[float], float]
    kind: ConversionKind = ConversionKind.LINEAR

    def __str__(self) -> str:
        return f"{self.name} ({self.symbol})"


@dataclass(frozen=True)
class QuantityCategory:
    """Категория физической величины."""

    key: str
    title: str
    base_unit_code: str
    units: tuple[Unit, ...] = field(default_factory=tuple)

    def find_unit(self, code: str) -> Unit | None:
        for unit in self.units:
            if unit.code == code:
                return unit
        return None

    def unit_codes(self) -> list[str]:
        return [unit.code for unit in self.units]


@dataclass(frozen=True)
class ConversionRequest:
    """Запрос на конвертацию."""

    category_key: str
    value: float
    from_unit_code: str
    to_unit_code: str


@dataclass(frozen=True)
class ConversionResult:
    """Результат конвертации."""

    value: float
    from_unit: Unit
    to_unit: Unit
    category_title: str

    def formatted(self, precision: int = 8) -> str:
        text = f"{self.value:.{precision}g}"
        return f"{text} {self.to_unit.symbol}"
