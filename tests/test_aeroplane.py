"""Тесты для класса Aeroplane."""

import pytest
from aeroplane import Aeroplane


def test_valid_creation() -> None:
    """Проверка корректного создания объекта."""
    plane = Aeroplane("abc123", "ABC", "Russia", 250.5, 10000)
    assert plane.icao24 == "abc123"
    assert plane.callsign == "ABC"
    assert plane.origin_country == "Russia"
    assert plane.velocity == 250.5
    assert plane.altitude == 10000


def test_none_values() -> None:
    """Проверка, что None заменяются на значения по умолчанию."""
    plane = Aeroplane("def456", None, "USA", None, None)
    assert plane.callsign == ''
    assert plane.velocity == 0.0
    assert plane.altitude == 0.0


def test_validation_errors() -> None:
    """Проверка, что валидация выбрасывает исключения при неверных данных."""
    with pytest.raises(ValueError):
        Aeroplane("", "A", "RU", 100, 1000)
    with pytest.raises(TypeError):
        Aeroplane(123, "A", "RU", 100, 1000)  # type: ignore


def test_comparison_by_altitude() -> None:
    """Проверка магических методов сравнения по высоте."""
    low = Aeroplane("a", "A", "RU", 0, 1000)
    high = Aeroplane("b", "B", "RU", 0, 2000)
    assert low < high
    assert high > low
    assert low <= high
    assert high >= low


def test_faster_than() -> None:
    """Проверка сравнения по скорости."""
    slow = Aeroplane("a", "A", "RU", 100, 1000)
    fast = Aeroplane("b", "B", "RU", 200, 1000)
    assert fast.faster_than(slow)
    assert slow.slower_than(fast)


def test_from_opensky_state() -> None:
    """Проверка создания объекта из данных OpenSky."""
    state = ["abc", "CALL", "Canada", 12345, 12346, 50.0, 30.0,
             10500.0, False, 220.5, 45.0, 0.0, [], 10500.0, "1234", False, 0]
    plane = Aeroplane.from_opensky_state(state)
    assert plane is not None
    assert plane.icao24 == "abc"
    assert plane.callsign == "CALL"
    assert plane.origin_country == "Canada"
    assert plane.velocity == 220.5
    assert plane.altitude == 10500.0


def test_from_opensky_state_invalid() -> None:
    """Проверка, что при некорректных данных возвращается None."""
    assert Aeroplane.from_opensky_state([]) is None
