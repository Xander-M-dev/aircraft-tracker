"""Тесты для JSONSaver."""

import json
import tempfile
import os
import pytest
from json_saver import JSONSaver
from aeroplane import Aeroplane


@pytest.fixture
def temp_json_saver() -> JSONSaver:
    """Фикстура: создаёт временный файл и возвращает JSONSaver."""
    fd, path = tempfile.mkstemp(suffix='.json')
    os.close(fd)
    saver = JSONSaver(path)
    yield saver
    if os.path.exists(path):
        os.unlink(path)


def test_add_and_get(temp_json_saver: JSONSaver) -> None:
    """Проверка добавления и получения самолёта."""
    plane = Aeroplane("abc", "CALL", "Russia", 200.0, 5000.0)
    temp_json_saver.add_aeroplane(plane)

    planes = temp_json_saver.get_aeroplanes()
    assert len(planes) == 1
    assert planes[0].icao24 == "abc"
    assert planes[0].origin_country == "Russia"


def test_no_duplicates(temp_json_saver: JSONSaver) -> None:
    """Проверка, что дубликаты не добавляются."""
    plane = Aeroplane("abc", "CALL", "Russia", 200.0, 5000.0)
    temp_json_saver.add_aeroplane(plane)
    temp_json_saver.add_aeroplane(plane)  # повтор
    planes = temp_json_saver.get_aeroplanes()
    assert len(planes) == 1


def test_filter_by_country(temp_json_saver: JSONSaver) -> None:
    """Проверка фильтрации по стране регистрации."""
    plane1 = Aeroplane("a", "A", "Russia", 100, 1000)
    plane2 = Aeroplane("b", "B", "USA", 200, 2000)
    temp_json_saver.add_aeroplane(plane1)
    temp_json_saver.add_aeroplane(plane2)

    filtered = temp_json_saver.get_aeroplanes(filters={'origin_country': 'Russia'})
    assert len(filtered) == 1
    assert filtered[0].icao24 == "a"


def test_delete(temp_json_saver: JSONSaver) -> None:
    """Проверка удаления самолёта."""
    plane = Aeroplane("abc", "CALL", "Russia", 200.0, 5000.0)
    temp_json_saver.add_aeroplane(plane)
    temp_json_saver.delete_aeroplane(plane)
    planes = temp_json_saver.get_aeroplanes()
    assert len(planes) == 0
