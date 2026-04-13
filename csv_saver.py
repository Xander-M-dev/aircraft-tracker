"""Реализация сохранения в CSV-файл."""

import csv
import os
from typing import List, Optional, Dict, Any
from file_saver import BaseFileSaver
from aeroplane import Aeroplane


class CSVSaver(BaseFileSaver):
    """Сохранение данных о самолётах в CSV-файл."""

    def __init__(self, filename: str = "aeroplanes.csv") -> None:
        """Имя CSV-файла."""
        self.__filename = filename
        self.__fieldnames = ['icao24', 'callsign', 'origin_country', 'velocity', 'altitude']

    def _load_data(self) -> List[Dict[str, Any]]:
        """Загружает данные из CSV-файла. Возвращает список словарей."""
        if not os.path.exists(self.__filename):
            return []
        try:
            with open(self.__filename, 'r', encoding='utf-8', newline='') as f:
                reader = csv.DictReader(f)
                return list(reader)
        except (IOError, csv.Error):
            return []

    def _save_data(self, data: List[Dict[str, Any]]) -> None:
        """Сохраняет список словарей в CSV-файл."""
        with open(self.__filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=self.__fieldnames)
            writer.writeheader()
            writer.writerows(data)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет самолёт, если его ещё нет в файле."""
        data = self._load_data()
        for row in data:
            if row.get('icao24') == aeroplane.icao24:
                return
        new_row = {
            'icao24': aeroplane.icao24,
            'callsign': aeroplane.callsign,
            'origin_country': aeroplane.origin_country,
            'velocity': aeroplane.velocity,
            'altitude': aeroplane.altitude
        }
        data.append(new_row)
        self._save_data(data)

    def get_aeroplanes(self, filters: Optional[Dict[str, Any]] = None) -> List[Aeroplane]:
        """Загружает и фильтрует данные, возвращает список Aeroplane."""
        data = self._load_data()
        result = []
        for row in data:
            if filters:
                match = True
                for key, val in filters.items():
                    if key in ('velocity', 'altitude'):
                        row_val = float(row.get(key, 0))
                    else:
                        row_val = row.get(key, '')
                    if row_val != val:
                        match = False
                        break
                if not match:
                    continue
            try:
                plane = Aeroplane(
                    icao24=row['icao24'],
                    callsign=row.get('callsign', ''),
                    origin_country=row['origin_country'],
                    velocity=float(row.get('velocity', 0)),
                    altitude=float(row.get('altitude', 0))
                )
                result.append(plane)
            except (KeyError, ValueError, TypeError):
                continue
        return result

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет запись по icao24."""
        data = self._load_data()
        new_data = [row for row in data if row.get('icao24') != aeroplane.icao24]
        if len(new_data) != len(data):
            self._save_data(new_data)
            