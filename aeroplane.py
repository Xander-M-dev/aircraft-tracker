"""Модуль с классом Aeroplane, представляющим один самолёт."""

from typing import Optional, Any


class Aeroplane:
    """
    Класс для хранения информации о самолёте.
    Сравнение экземпляров по высоте полёта (baro_altitude) через магические методы.
    Для сравнения по скорости методы faster_than и slower_than.
    """

    __slots__ = ('__icao24', '__callsign', '__origin_country',
                 '__velocity', '__altitude')

    def __init__(self, icao24: str, callsign: Optional[str], origin_country: str,
                 velocity: Optional[float], altitude: Optional[float]) -> None:
        """Инициализация самолёта."""
        self.__icao24 = self.__validate_icao24(icao24)
        self.__callsign = self.__validate_callsign(callsign)
        self.__origin_country = self.__validate_origin_country(origin_country)
        self.__velocity = self.__validate_velocity(velocity)
        self.__altitude = self.__validate_altitude(altitude)

    # Геттеры
    @property
    def icao24(self) -> str:
        return self.__icao24

    @property
    def callsign(self) -> str:
        """Возвращает позывной, заменяя None на пустую строку."""
        return self.__callsign if self.__callsign is not None else ''

    @property
    def origin_country(self) -> str:
        return self.__origin_country

    @property
    def velocity(self) -> float:
        return self.__velocity

    @property
    def altitude(self) -> float:
        return self.__altitude

    # Приватные методы
    @staticmethod
    def __validate_icao24(value: Any) -> str:
        if not isinstance(value, str):
            raise TypeError("icao24 должен быть строкой")
        if not value.strip():
            raise ValueError("icao24 не может быть пустым")
        return value.strip()

    @staticmethod
    def __validate_callsign(value: Optional[str]) -> Optional[str]:
        if value is None:
            return None
        if not isinstance(value, str):
            raise TypeError("callsign должен быть строкой или None")
        stripped = value.strip()
        return stripped if stripped else None

    @staticmethod
    def __validate_origin_country(value: Any) -> str:
        if not isinstance(value, str):
            raise TypeError("origin_country должен быть строкой")
        if not value.strip():
            raise ValueError("origin_country не может быть пустым")
        return value.strip()

    @staticmethod
    def __validate_velocity(value: Optional[float]) -> float:
        if value is None:
            return 0.0
        if not isinstance(value, (int, float)):
            raise TypeError("velocity должен быть числом или None")
        if value < 0:
            raise ValueError("velocity не может быть отрицательным")
        return float(value)

    @staticmethod
    def __validate_altitude(value: Optional[float]) -> float:
        if value is None:
            return 0.0
        if not isinstance(value, (int, float)):
            raise TypeError("altitude должен быть числом или None")
        return float(value)

    # Магические методы сравнения по высоте
    def __lt__(self, other: 'Aeroplane') -> bool:
        """Меньше по высоте."""
        return self.altitude < other.altitude

    def __le__(self, other: 'Aeroplane') -> bool:
        return self.altitude <= other.altitude

    def __gt__(self, other: 'Aeroplane') -> bool:
        return self.altitude > other.altitude

    def __ge__(self, other: 'Aeroplane') -> bool:
        return self.altitude >= other.altitude

    # Методы сравнения по скорости
    def faster_than(self, other: 'Aeroplane') -> bool:
        """Возвращает True, если текущий самолёт быстрее другого."""
        return self.velocity > other.velocity

    def slower_than(self, other: 'Aeroplane') -> bool:
        """Возвращает True, если текущий самолёт медленнее другого."""
        return self.velocity < other.velocity

    # Метод для создания объекта из данных OpenSky
    @classmethod
    def from_opensky_state(cls, state: list) -> Optional['Aeroplane']:
        """Создаёт экземпляр Aeroplane из элемента списка 'states' от OpenSky."""
        try:
            icao24 = state[0]
            callsign = state[1]
            origin_country = state[2]
            velocity = state[9]
            altitude = state[7]
            if not origin_country:
                return None
            return cls(icao24, callsign, origin_country, velocity, altitude)
        except (IndexError, TypeError, ValueError):
            return None

    def __repr__(self) -> str:
        return (f"Aeroplane(icao24={self.icao24!r}, callsign={self.callsign!r}, "
                f"origin_country={self.origin_country!r}, velocity={self.velocity}, altitude={self.altitude})")
