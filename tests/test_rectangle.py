import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'base'))

import rectangle

class TestRectangle(unittest.TestCase):
    """
    Тесты для модуля rectangle.py
    """
    
    def test_area_normal(self):
        """Тест площади прямоугольника с нормальными значениями"""
        self.assertEqual(rectangle.area(5, 10), 50)
        self.assertEqual(rectangle.area(3, 7), 21)
        self.assertEqual(rectangle.area(2.5, 4), 10.0)
    
    def test_area_zero(self):
        """Тест площади прямоугольника с нулевыми сторонами"""
        self.assertEqual(rectangle.area(0, 10), 0)
        self.assertEqual(rectangle.area(5, 0), 0)
        self.assertEqual(rectangle.area(0, 0), 0)
    
    def test_area_negative(self):
        """Тест площади прямоугольника с отрицательными сторонами"""
        # Ожидаем корректное математическое поведение (отрицательная площадь)
        self.assertEqual(rectangle.area(-5, 10), -50)
        self.assertEqual(rectangle.area(5, -10), -50)
        self.assertEqual(rectangle.area(-5, -10), 50)
    
    def test_area_square_case(self):
        """Тест площади квадрата как частного случая прямоугольника"""
        self.assertEqual(rectangle.area(5, 5), 25)
    
    def test_perimeter_normal(self):
        """Тест периметра прямоугольника с нормальными значениями"""
        self.assertEqual(rectangle.perimetr(5, 10), 30)
        self.assertEqual(rectangle.perimetr(3, 7), 20)
        self.assertEqual(rectangle.perimetr(2.5, 4), 13.0)
    
    def test_perimeter_zero(self):
        """Тест периметра прямоугольника с нулевыми сторонами"""
        self.assertEqual(rectangle.perimetr(0, 10), 20)
        self.assertEqual(rectangle.perimetr(5, 0), 10)
        self.assertEqual(rectangle.perimetr(0, 0), 0)
    
    def test_perimeter_negative(self):
        """Тест периметра прямоугольника с отрицательными сторонами"""
        self.assertEqual(rectangle.perimetr(-5, 10), 10)
        self.assertEqual(rectangle.perimetr(5, -10), -10)
        self.assertEqual(rectangle.perimetr(-5, -10), -30)
    
    def test_perimeter_square_case(self):
        """Тест периметра квадрата как частного случая прямоугольника"""
        self.assertEqual(rectangle.perimetr(5, 5), 20)

if __name__ == '__main__':
    unittest.main()