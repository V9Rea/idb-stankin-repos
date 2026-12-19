"""Каталог категорий и единиц измерения."""

from __future__ import annotations

from app.core.exceptions import CategoryNotFoundError
from app.domain.models import ConversionKind, QuantityCategory, Unit


def _linear(factor: float) -> tuple:
    """Фабрики линейного преобразования к базовой единице."""

    def to_base(value: float) -> float:
        return value * factor

    def from_base(value: float) -> float:
        return value / factor

    return to_base, from_base


def _unit(code: str, name: str, symbol: str, factor: float) -> Unit:
    to_base, from_base = _linear(factor)
    return Unit(code=code, name=name, symbol=symbol, to_base=to_base, from_base=from_base)


def _temperature_unit(code: str, name: str, symbol: str) -> Unit:
    converters = {
        "celsius": (
            lambda v: v,
            lambda v: v,
        ),
        "fahrenheit": (
            lambda v: (v - 32.0) * 5.0 / 9.0,
            lambda v: v * 9.0 / 5.0 + 32.0,
        ),
        "kelvin": (
            lambda v: v - 273.15,
            lambda v: v + 273.15,
        ),
    }
    to_base, from_base = converters[code]
    return Unit(
        code=code,
        name=name,
        symbol=symbol,
        to_base=to_base,
        from_base=from_base,
        kind=ConversionKind.TEMPERATURE,
    )


class QuantityCatalog:
    """Реестр поддерживаемых физических величин."""

    def __init__(self) -> None:
        self._categories: dict[str, QuantityCategory] = {
            category.key: category for category in self._build_categories()
        }

    def all_categories(self) -> list[QuantityCategory]:
        return list(self._categories.values())

    def get_category(self, key: str) -> QuantityCategory:
        category = self._categories.get(key)
        if category is None:
            raise CategoryNotFoundError(f"Категория не найдена: {key}")
        return category

    def default_category_key(self) -> str:
        return "length"

    @staticmethod
    def _build_categories() -> list[QuantityCategory]:
        return [
            QuantityCategory(
                key="length",
                title="Длина",
                base_unit_code="meter",
                units=(
                    _unit("meter", "Метр", "m", 1.0),
                    _unit("kilometer", "Километр", "km", 1000.0),
                    _unit("centimeter", "Сантиметр", "cm", 0.01),
                    _unit("millimeter", "Миллиметр", "mm", 0.001),
                    _unit("mile", "Миля", "mi", 1609.344),
                    _unit("yard", "Ярд", "yd", 0.9144),
                    _unit("foot", "Фут", "ft", 0.3048),
                    _unit("inch", "Дюйм", "in", 0.0254),
                ),
            ),
            QuantityCategory(
                key="mass",
                title="Масса",
                base_unit_code="kilogram",
                units=(
                    _unit("kilogram", "Килограмм", "kg", 1.0),
                    _unit("gram", "Грамм", "g", 0.001),
                    _unit("milligram", "Миллиграмм", "mg", 0.000001),
                    _unit("tonne", "Тонна", "t", 1000.0),
                    _unit("pound", "Фунт", "lb", 0.45359237),
                    _unit("ounce", "Унция", "oz", 0.028349523125),
                ),
            ),
            QuantityCategory(
                key="temperature",
                title="Температура",
                base_unit_code="celsius",
                units=(
                    _temperature_unit("celsius", "Цельсий", "°C"),
                    _temperature_unit("fahrenheit", "Фаренгейт", "°F"),
                    _temperature_unit("kelvin", "Кельвин", "K"),
                ),
            ),
            QuantityCategory(
                key="time",
                title="Время",
                base_unit_code="second",
                units=(
                    _unit("second", "Секунда", "s", 1.0),
                    _unit("minute", "Минута", "min", 60.0),
                    _unit("hour", "Час", "h", 3600.0),
                    _unit("day", "Сутки", "d", 86400.0),
                    _unit("week", "Неделя", "wk", 604800.0),
                ),
            ),
            QuantityCategory(
                key="area",
                title="Площадь",
                base_unit_code="square_meter",
                units=(
                    _unit("square_meter", "Кв. метр", "m²", 1.0),
                    _unit("square_kilometer", "Кв. километр", "km²", 1_000_000.0),
                    _unit("hectare", "Гектар", "ha", 10_000.0),
                    _unit("acre", "Акр", "ac", 4046.8564224),
                    _unit("square_foot", "Кв. фут", "ft²", 0.09290304),
                ),
            ),
            QuantityCategory(
                key="volume",
                title="Объём",
                base_unit_code="cubic_meter",
                units=(
                    _unit("cubic_meter", "Куб. метр", "m³", 1.0),
                    _unit("liter", "Литр", "L", 0.001),
                    _unit("milliliter", "Миллилитр", "mL", 0.000001),
                    _unit("gallon_us", "Галлон (США)", "gal", 0.003785411784),
                    _unit("cubic_foot", "Куб. фут", "ft³", 0.028316846592),
                ),
            ),
            QuantityCategory(
                key="speed",
                title="Скорость",
                base_unit_code="meter_per_second",
                units=(
                    _unit("meter_per_second", "Метр/сек", "m/s", 1.0),
                    _unit("kilometer_per_hour", "Километр/час", "km/h", 1000.0 / 3600.0),
                    _unit("mile_per_hour", "Миля/час", "mph", 1609.344 / 3600.0),
                    _unit("knot", "Узел", "kn", 1852.0 / 3600.0),
                ),
            ),
            QuantityCategory(
                key="pressure",
                title="Давление",
                base_unit_code="pascal",
                units=(
                    _unit("pascal", "Паскаль", "Pa", 1.0),
                    _unit("kilopascal", "Килопаскаль", "kPa", 1000.0),
                    _unit("bar", "Бар", "bar", 100_000.0),
                    _unit("atmosphere", "Атмосфера", "atm", 101_325.0),
                    _unit("psi", "PSI", "psi", 6894.757293168),
                    _unit("mmhg", "мм рт. ст.", "mmHg", 133.322387415),
                ),
            ),
            QuantityCategory(
                key="energy",
                title="Энергия",
                base_unit_code="joule",
                units=(
                    _unit("joule", "Джоуль", "J", 1.0),
                    _unit("kilojoule", "Килоджоуль", "kJ", 1000.0),
                    _unit("calorie", "Калория", "cal", 4.184),
                    _unit("kilocalorie", "Килокалория", "kcal", 4184.0),
                    _unit("watt_hour", "Вт·ч", "Wh", 3600.0),
                    _unit("kilowatt_hour", "кВт·ч", "kWh", 3_600_000.0),
                ),
            ),
        ]
