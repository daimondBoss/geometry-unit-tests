import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'base'))

import square
class TestSquare(unittest.TestCase):
    """
    Тесты для модуля square.py
    """
    
    def test_area_normal(self):
        """Тест площади квадрата с нормальными значениями"""
        self.assertEqual(square.area(5), 25)
        self.assertEqual(square.area(3), 9)
        self.assertEqual(square.area(2.5), 6.25)
    
    def test_area_zero(self):
        """Тест площади квадрата с нулевой стороной"""
        self.assertEqual(square.area(0), 0)
    
    def test_area_negative(self):
        """Тест площади квадрата с отрицательной стороной"""
        # Ожидаем корректное математическое поведение
        self.assertEqual(square.area(-5), 25)
    
    def test_perimeter_normal(self):
        """Тест периметра квадрата с нормальными значениями"""
        self.assertEqual(square.perimeter(5), 20)
        self.assertEqual(square.perimeter(3), 12)
        self.assertEqual(square.perimeter(2.5), 10.0)
    
    def test_perimeter_zero(self):
        """Тест периметра квадрата с нулевой стороной"""
        self.assertEqual(square.perimeter(0), 0)
    
    def test_perimeter_negative(self):
        """Тест периметра квадрата с отрицательной стороной"""
        self.assertEqual(square.perimeter(-5), -20)

if __name__ == '__main__':
    unittest.main()