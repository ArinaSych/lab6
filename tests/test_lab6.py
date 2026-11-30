"""
Юніт-тести для Лабораторної роботи № 6.

Студенти повинні доповнити цей файл тестами для своїх рішень.
"""
import unittest

from src.list_operations.statistics import average, max_value, min_value
from src.list_operations.transformations import sort_list, reverse_list, remove_duplicates

class TestLab6(unittest.TestCase):

    def test_example(self):
        """Приклад тестового випадку."""
        self.assertEqual(2 + 2, 4)

    # тести для модуля statistics
    def test_average(self):
        """Тест для функції average."""
        self.assertEqual(average([1, 2, 3, 4]), 2.5)
        self.assertEqual(average([10, 20]), 15)
        self.assertEqual(average([]), 0)

    def test_max_value(self):
        """Тест для функції max_value."""
        self.assertEqual(max_value([1, 5, 3]), 5)
        self.assertIsNone(max_value([]))

    def test_min_value(self):
        """Тест для функції min_value."""
        self.assertEqual(min_value([4, 2, 9]), 2)
        self.assertIsNone(min_value([]))

    # тести для модуля transformations
    def test_sort_list(self):
        """Тест для функції sort_list."""
        self.assertEqual(sort_list([3, 1, 2]), [1, 2, 3])

    def test_reverse_list(self):
        """Тест для функції reverse_list."""
        self.assertEqual(reverse_list([1, 2, 3]), [3, 2, 1])

    def test_remove_duplicates(self):
        """Тест для функції remove_duplicates."""
        self.assertEqual(remove_duplicates([1, 2, 2, 3, 1]), [1, 2, 3])



if __name__ == '__main__':
    unittest.main()
