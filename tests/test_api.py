"""Тесты для APIAdapter."""

from unittest.mock import patch, Mock
from api import APIAdapter


@patch('api.requests.get')
def test_get_aeroplanes_success(mock_get: Mock) -> None:
    """Проверка успешного получения данных."""
    mock_resp_conn = Mock()
    mock_resp_conn.status_code = 200
    mock_resp_nom = Mock()
    mock_resp_nom.json.return_value = [{'boundingbox': ['10', '20', '30', '40']}]
    mock_resp_nom.status_code = 200
    mock_resp_sky = Mock()
    mock_resp_sky.json.return_value = {'states': [['abc', 'CALL', 'Canada', None, None, None, None, 10000, None, 200]]}
    mock_resp_sky.status_code = 200

    mock_get.side_effect = [mock_resp_conn, mock_resp_nom, mock_resp_sky]

    adapter = APIAdapter()
    result = adapter.get_aeroplanes("Canada")
    assert result is not None
    assert len(result) == 1
    assert result[0][0] == 'abc'


@patch('api.requests.get')
def test_get_aeroplanes_country_not_found(mock_get: Mock) -> None:
    """Проверка, когда страна не найдена в Nominatim."""
    mock_resp_conn = Mock()
    mock_resp_conn.status_code = 200
    mock_resp_nom = Mock()
    mock_resp_nom.json.return_value = []
    mock_resp_nom.status_code = 200

    mock_get.side_effect = [mock_resp_conn, mock_resp_nom]

    adapter = APIAdapter()
    result = adapter.get_aeroplanes("NonExistentCountry")
    assert result is None
