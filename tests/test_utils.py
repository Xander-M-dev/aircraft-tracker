"""Тесты для вспомогательных функций."""

from aeroplane import Aeroplane
from utils import (
    filter_by_origin_country,
    filter_by_altitude_range,
    get_top_n_by_altitude,
    parse_altitude_range
)


def test_filter_by_origin_country() -> None:
    """Фильтрация по стране регистрации."""
    planes = [
        Aeroplane("a", "A", "Russia", 100, 1000),
        Aeroplane("b", "B", "USA", 200, 2000),
        Aeroplane("c", "C", "Russia", 150, 1500),
    ]
    filtered = filter_by_origin_country(planes, ["Russia"])
    assert len(filtered) == 2
    assert all(p.origin_country == "Russia" for p in filtered)


def test_filter_by_altitude_range() -> None:
    """Фильтрация по диапазону высот."""
    planes = [
        Aeroplane("a", "A", "RU", 0, 1000),
        Aeroplane("b", "B", "RU", 0, 2000),
        Aeroplane("c", "C", "RU", 0, 3000),
    ]
    filtered = filter_by_altitude_range(planes, 1500, 2500)
    assert len(filtered) == 1
    assert filtered[0].altitude == 2000


def test_get_top_n_by_altitude() -> None:
    """Топ N по высоте."""
    planes = [
        Aeroplane("a", "A", "RU", 0, 1000),
        Aeroplane("b", "B", "RU", 0, 5000),
        Aeroplane("c", "C", "RU", 0, 3000),
    ]
    top2 = get_top_n_by_altitude(planes, 2)
    assert len(top2) == 2
    assert top2[0].altitude == 5000
    assert top2[1].altitude == 3000


def test_parse_altitude_range() -> None:
    """Парсинг строки диапазона высот."""
    assert parse_altitude_range("1000 - 2000") == (1000.0, 2000.0)
    assert parse_altitude_range("1000 -") == (1000.0, None)
    assert parse_altitude_range("- 2000") == (None, 2000.0)
    assert parse_altitude_range("1500") == (1500.0, 1500.0)
    assert parse_altitude_range("") == (None, None)
    