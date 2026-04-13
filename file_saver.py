"""Абстрактный класс для сохранения и загрузки данных о самолётах."""

from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from aeroplane import Aeroplane


class BaseFileSaver(ABC):
    """Абстрактный класс для работы с хранилищем данных."""

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавить информацию о самолёте в хранилище."""
        pass

    @abstractmethod
    def get_aeroplanes(self, filters: Optional[Dict[str, Any]] = None) -> List[Aeroplane]:
        """Получает список самолётов, возможно с фильтрацией."""
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет информацию о самолёте из хранилища."""
        pass
