"""Вспомогательные функции для работы со списками самолётов."""

from typing import List, Optional, Tuple
from aeroplane import Aeroplane


def filter_by_origin_country(aeroplanes: List[Aeroplane], countries: List[str]) -> List[Aeroplane]:
    """Фильтрует самолёты по стране регистрации."""
    if not countries:
        return aeroplanes
    lower_countries = [c.lower() for c in countries]
    return [a for a in aeroplanes if a.origin_country.lower() in lower_countries]


def filter_by_altitude_range(aeroplanes: List[Aeroplane], min_alt: Optional[float], max_alt: Optional[float]) -> List[Aeroplane]:
    """Фильтрует самолёты по диапазону высоты."""
    result = aeroplanes
    if min_alt is not None:
        result = [a for a in result if a.altitude >= min_alt]
    if max_alt is not None:
        result = [a for a in result if a.altitude <= max_alt]
    return result


def sort_by_altitude_desc(aeroplanes: List[Aeroplane]) -> List[Aeroplane]:
    """Сортирует список по убыванию высоты."""
    return sorted(aeroplanes, reverse=True)


def get_top_n_by_altitude(aeroplanes: List[Aeroplane], n: int) -> List[Aeroplane]:
    """Возвращает первые N самолётов с наибольшей высотой."""
    sorted_planes = sort_by_altitude_desc(aeroplanes)
    return sorted_planes[:n]


def parse_altitude_range(range_str: str) -> Tuple[Optional[float], Optional[float]]:
    """
    Парсит строку вида "10000 - 20000" или "10000 -" или "- 20000".
    Возвращает (min, max). Если часть пропущена, то None.
    """
    if not range_str.strip():
        return None, None
    parts = range_str.split('-')
    if len(parts) == 1:
        try:
            val = float(parts[0].strip())
            return val, val
        except ValueError:
            return None, None
    else:
        left = parts[0].strip()
        right = parts[1].strip()
        min_val = float(left) if left else None
        max_val = float(right) if right else None
        return min_val, max_val
