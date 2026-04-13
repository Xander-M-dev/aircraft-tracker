"""
Модуль для работы с API Nominatim (OpenStreetMap) и OpenSky.
Содержит абстрактный базовый класс и его реализацию.
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, List
import requests


class BaseAPI(ABC):
    """Абстрактный класс для работы с API."""

    @abstractmethod
    def _connect(self) -> bool:
        """Приватный метод для проверки соединения с API."""
        pass

    @abstractmethod
    def get_aeroplanes(self, country: str) -> Optional[List[Dict[str, Any]]]:
        """Получает список самолётов для заданной страны."""
        pass


class APIAdapter(BaseAPI):
    """Реализация API для Nominatim и OpenSky."""

    def __init__(self) -> None:
        """Инициализация: задаём базовые URL и заголовки."""
        self.__openstreetmap_url = 'https://nominatim.openstreetmap.org/search'
        self.__opensky_url = 'https://opensky-network.org/api/states/all'
        self.__headers_nominatim = {'User-Agent': 'course-work-tracker/1.0'}

    def _connect(self) -> bool:
        """Проверяет доступность OpenSky API быстрым GET-запросом."""
        try:
            response = requests.get(self.__opensky_url, params={'lamin': 0, 'lamax': 0, 'lomin': 0, 'lomax': 0})
            return response.status_code == 200
        except requests.RequestException:
            return False

    def __get_country_bounding_box(self, country: str) -> Optional[List[str]]:
        """Приватный метод: запрашивает у Nominatim bounding box страны."""
        params = {
            'country': country,
            'format': 'json',
            'limit': 1
        }
        try:
            resp = requests.get(self.__openstreetmap_url, params=params, headers=self.__headers_nominatim)
            resp.raise_for_status()
            data = resp.json()
            if not data:
                print(f"Страна '{country}' не найдена.")
                return None
            bounding_box = data[0].get('boundingbox')
            if not bounding_box or len(bounding_box) != 4:
                print("Некорректный формат bounding box.")
                return None
            return bounding_box
        except (requests.RequestException, KeyError, IndexError, ValueError) as e:
            print(f"Ошибка при запросе к Nominatim: {e}")
            return None

    def __fetch_opensky_data(self, lamin: str, lamax: str, lomin: str, lomax: str) -> Optional[Dict[str, Any]]:
        """Приватный метод: запрашивает данные OpenSky в заданном прямоугольнике."""
        params = {
            'lamin': lamin,
            'lamax': lamax,
            'lomin': lomin,
            'lomax': lomax
        }
        try:
            resp = requests.get(self.__opensky_url, params=params)
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            print(f"Ошибка при запросе к OpenSky: {e}")
            return None

    def get_aeroplanes(self, country: str) -> Optional[List[Dict[str, Any]]]:
        """Основной публичный метод: получает список самолётов для страны."""
        if not self._connect():
            print("Не удалось подключиться к OpenSky API.")
            return None

        bbox = self.__get_country_bounding_box(country)
        if bbox is None:
            return None

        south, north, west, east = bbox

        data = self.__fetch_opensky_data(south, north, west, east)
        if data is None:
            return None

        states = data.get('states')
        if states is None:
            print("API OpenSky не вернул поле 'states'.")
            return None
        return states
