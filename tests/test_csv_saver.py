"""Тесты для CSVSaver."""

import tempfile
import os
import pytest
from csv_saver import CSVSaver
from aeroplane import Aeroplane


@pytest.fixture
def temp_csv_saver() -> CSVSaver:
    """Фикстура: создаёт временный CSV-файл."""
    fd, path = tempfile.mkstemp(suffix='.csv')
    os.close(fd)
    saver = CSVSaver(path)
    yield saver
    if os.path.exists(path):
        os.unlink(path)


def test_csv_add_and_get(temp_csv_saver: CSVSaver) -> None:
    """Проверка добавления и получения из CSV."""
    plane = Aeroplane("abc", "CALL", "Russia", 200.0, 5000.0)
    temp_csv_saver.add_aeroplane(plane)

    planes = temp_csv_saver.get_aeroplanes()
    assert len(planes) == 1
    assert planes[0].icao24 == "abc"
    assert planes[0].velocity == 200.0
