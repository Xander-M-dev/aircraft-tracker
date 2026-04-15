"""Тесты для main.py (пользовательский интерфейс)."""
from unittest.mock import patch, MagicMock
import sys
from io import StringIO
import pytest
from main import user_interaction, print_aeroplanes
from aeroplane import Aeroplane


def test_print_aeroplanes_empty(capsys):
    """Проверка вывода пустого списка."""
    print_aeroplanes([], "Тест")
    captured = capsys.readouterr()
    assert "нет данных" in captured.out


def test_print_aeroplanes_with_data(capsys):
    """Проверка вывода списка самолётов."""
    planes = [Aeroplane("a", "CALL", "Russia", 200, 5000)]
    print_aeroplanes(planes, "Результат")
    captured = capsys.readouterr()
    assert "Позывной: CALL" in captured.out
    assert "Страна: Russia" in captured.out


@patch('builtins.input', side_effect=['Russia', '1', '3', '0'])
@patch('main.APIAdapter')
@patch('main.JSONSaver')
def test_user_interaction_flow(mock_saver, mock_api, mock_input):
    """Тест основного потока пользовательского взаимодействия (с моками)."""
    # Настраиваем мок API
    mock_api_instance = MagicMock()
    mock_api.return_value = mock_api_instance
    mock_api_instance.get_aeroplanes.return_value = [
        ["abc", "CALL1", "Russia", None, None, None, None, 10000, None, 200],
        ["def", "CALL2", "USA", None, None, None, None, 5000, None, 150]
    ]

    mock_saver_instance = MagicMock()
    mock_saver.return_value = mock_saver_instance

    with patch('sys.stdout', new_callable=StringIO):
        user_interaction()

    mock_api_instance.get_aeroplanes.assert_called_with('Russia')
    assert mock_saver_instance.add_aeroplane.call_count == 2
