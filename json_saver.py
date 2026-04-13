"""Реализация сохранения в JSON-файл."""

import json
import os
from typing import List, Optional, Dict, Any
from file_saver import BaseFileSaver
from aeroplane import Aeroplane


class JSONSaver(BaseFileSaver):
    """Сохранение данных о самолётах в JSON-файл."""

    def __init__(self, filename: str = "aeroplanes.json") -> None:
        """Имя JSON-файла (будет создан в текущей папке)."""
        self.__filename = filename

    def _load_data(self) -> List[Dict[str, Any]]:
        """Загружает данные из JSON-файла. Если файла нет, возвращает пустой список."""
        if not os.path.exists(self.__filename):
            return []
        try:
            with open(self.__filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
                else:
                    return []
        except (json.JSONDecodeError, IOError):
            return []

    def _save_data(self, data: List[Dict[str, Any]]) -> None:
        """Сохраняет список словарей в JSON-файл."""
        with open(self.__filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет самолёт, если его ещё нет в файле (по icao24)."""
        data = self._load_data()
        for item in data:
            if item.get('icao24') == aeroplane.icao24:
                return
        new_entry = {
            'icao24': aeroplane.icao24,
            'callsign': aeroplane.callsign,
            'origin_country': aeroplane.origin_country,
            'velocity': aeroplane.velocity,
            'altitude': aeroplane.altitude
        }
        data.append(new_entry)
        self._save_data(data)

    def get_aeroplanes(self, filters: Optional[Dict[str, Any]] = None) -> List[Aeroplane]:
        """
        Возвращает список объектов Aeroplane, отфильтрованных по условиям.
        Фильтры: ключ - имя атрибута, значение - значение для сравнения.
        Поддерживается фильтр 'origin_country'.
        """
        data = self._load_data()
        result = []
        for item in data:
            if filters:
                match = True
                for key, val in filters.items():
                    if item.get(key) != val:
                        match = False
                        break
                if not match:
                    continue
            try:
                aeroplane = Aeroplane(
                    icao24=item['icao24'],
                    callsign=item.get('callsign'),
                    origin_country=item['origin_country'],
                    velocity=item.get('velocity', 0.0),
                    altitude=item.get('altitude', 0.0)
                )
                result.append(aeroplane)
            except (KeyError, TypeError, ValueError):
                continue
        return result

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет запись о самолёте по icao24."""
        data = self._load_data()
        new_data = [item for item in data if item.get('icao24') != aeroplane.icao24]
        if len(new_data) != len(data):
            self._save_data(new_data)
