"""
Основна програма для Лабораторної роботи № 6.
"""

import math
import requests

from src.list_operations.statistics import average, max_value, min_value
from src.list_operations.transformations import sort_list, reverse_list, remove_duplicates

def main():
    """Основна функція для демонстрації використання модулів та пакетів."""
    
    # модуль стандартної бібліотеки math
    print(f"Квадратний корінь з 16: {math.sqrt(16)}")

    # сторонній пакет requests
    try:
        response = requests.get("https://api.github.com", timeout=10)
        response.raise_for_status()
        print("Успішно підключено до GitHub API.")
    except requests.exceptions.RequestException as e:
        print(f"Не вдалося підключитися до GitHub API: {e}")

    # власний пакет list_operations
    print("\n=== Демонстрація власного пакета ===")
    numbers = [5, 2, 8, 2, 1, 9, 5]
    print(f"Початковий список: {numbers}")
    print(f"Середнє: {average(numbers)}")
    print(f"Максимум: {max_value(numbers)}")
    print(f"Мінімум: {min_value(numbers)}")
    print(f"Відсортований: {sort_list(numbers)}")
    print(f"Реверсований: {reverse_list(numbers)}")
    print(f"Без дублікатів: {remove_duplicates(numbers)}")


if __name__ == "__main__":
    main()
