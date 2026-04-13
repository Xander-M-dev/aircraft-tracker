"""Точка входа в программу."""

from api import APIAdapter
from aeroplane import Aeroplane
from json_saver import JSONSaver
from utils import (
    filter_by_origin_country,
    filter_by_altitude_range,
    get_top_n_by_altitude,
    parse_altitude_range
)
from typing import List, Optional


def print_aeroplanes(aeroplanes: List[Aeroplane], title: str = "Самолёты") -> None:
    """Выводит список самолётов в консоль в удобном формате."""
    if not aeroplanes:
        print(f"{title}: нет данных.")
        return
    print(f"\n{title} (всего {len(aeroplanes)}):")
    for i, plane in enumerate(aeroplanes, 1):
        print(f"{i}. Позывной: {plane.callsign or 'Нет'} | Страна: {plane.origin_country} | "
              f"Скорость: {plane.velocity:.1f} м/с | Высота: {plane.altitude:.0f} м")


def user_interaction() -> None:
    """Основная функция, управляющая диалогом с пользователем."""
    print("=== Трекер самолётов ===")

    country = input("Введите название страны (на английском, например 'Russia'): ").strip()
    if not country:
        print("Страна не введена. Завершение.")
        return

    api = APIAdapter()
    raw_states = api.get_aeroplanes(country)
    if raw_states is None:
        print("Не удалось получить данные от API. Проверьте подключение или название страны.")
        return

    aeroplanes = []
    for state in raw_states:
        plane = Aeroplane.from_opensky_state(state)
        if plane is not None:
            aeroplanes.append(plane)

    if not aeroplanes:
        print(f"В воздушном пространстве страны '{country}' самолётов не обнаружено.")
        return

    print(f"Получено {len(aeroplanes)} самолётов.")

    saver = JSONSaver()
    for plane in aeroplanes:
        saver.add_aeroplane(plane)
    print(f"Данные сохранены в файл {saver._JSONSaver__filename}.")

    current_list = aeroplanes.copy()
    while True:
        print("\nМеню действий:")
        print("1. Показать топ N самолётов по высоте")
        print("2. Отфильтровать по стране регистрации")
        print("3. Отфильтровать по диапазону высот")
        print("4. Показать текущий список")
        print("5. Сбросить фильтры")
        print("0. Выйти")

        choice = input("Ваш выбор: ").strip()
        if choice == '0':
            break
        elif choice == '1':
            try:
                n = int(input("Введите N: "))
                if n <= 0:
                    print("N должно быть положительным.")
                    continue
                top = get_top_n_by_altitude(current_list, n)
                print_aeroplanes(top, f"Топ {n} по высоте")
            except ValueError:
                print("Ошибка: введите целое число.")
        elif choice == '2':
            countries_str = input("Введите страны через запятую (например, Russia,United States): ")
            countries = [c.strip() for c in countries_str.split(',') if c.strip()]
            filtered = filter_by_origin_country(current_list, countries)
            if filtered:
                current_list = filtered
                print(f"Применён фильтр по странам: {', '.join(countries)}")
            else:
                print("Нет самолётов для выбранных стран.")
        elif choice == '3':
            range_str = input("Введите диапазон высот в метрах (например, '5000 - 10000'): ")
            min_alt, max_alt = parse_altitude_range(range_str)
            filtered = filter_by_altitude_range(current_list, min_alt, max_alt)
            if filtered:
                current_list = filtered
                print(f"Применён фильтр по высоте: {min_alt if min_alt is not None else 'любая'} - {max_alt if max_alt is not None else 'любая'}")
            else:
                print("Нет самолётов в указанном диапазоне высот.")
        elif choice == '4':
            print_aeroplanes(current_list, "Текущий список")
        elif choice == '5':
            current_list = aeroplanes.copy()
            print("Фильтры сброшены.")
        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    user_interaction()
