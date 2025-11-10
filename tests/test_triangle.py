import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'base'))

import triangle
class TestTriangle(unittest.TestCase):
    """
    Тесты для модуля triangle.py
    """
    
    def test_area_normal(self):
        """Тест площади треугольника с нормальными значениями"""
        self.assertEqual(triangle.area(10, 5), 25)
        self.assertEqual(triangle.area(6, 4), 12)
        self.assertEqual(triangle.area(3.0, 2.0), 3.0)
    
    def test_area_zero(self):
        """Тест площади треугольника с нулевыми значениями"""
        self.assertEqual(triangle.area(0, 5), 0)
        self.assertEqual(triangle.area(10, 0), 0)
        self.assertEqual(triangle.area(0, 0), 0)
    
    def test_area_negative(self):
        """Тест площади треугольника с отрицательными значениями"""
        self.assertEqual(triangle.area(-10, 5), -25)
        self.assertEqual(triangle.area(10, -5), -25)
        self.assertEqual(triangle.area(-10, -5), 25)
    
    def test_perimeter_normal(self):
        """Тест периметра треугольника с нормальными значениями"""
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)
        self.assertEqual(triangle.perimeter(5, 5, 5), 15)
        self.assertEqual(triangle.perimeter(2.5, 3.5, 4.0), 10.0)
    
    def test_perimeter_zero(self):
        """Тест периметра треугольника с нулевыми сторонами"""
        self.assertEqual(triangle.perimeter(0, 4, 5), 9)
        self.assertEqual(triangle.perimeter(3, 0, 5), 8)
        self.assertEqual(triangle.perimeter(3, 4, 0), 7)
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)
    
    def test_perimeter_negative(self):
        """Тест периметра треугольника с отрицательными сторонами"""
        self.assertEqual(triangle.perimeter(-3, 4, 5), 6)
        self.assertEqual(triangle.perimeter(3, -4, 5), 4)
        self.assertEqual(triangle.perimeter(3, 4, -5), 2)
        self.assertEqual(triangle.perimeter(-3, -4, -5), -12)

if __name__ == '__main__':
    unittest.main()