import unittest
import math
import circle

class TestCircle(unittest.TestCase):
    """
    Тесты для модуля circle.py
    """
    
    def test_area_normal(self):
        """Тест площади круга с нормальными значениями"""
        self.assertAlmostEqual(circle.area(1), math.pi)
        self.assertAlmostEqual(circle.area(5), math.pi * 25)
        self.assertAlmostEqual(circle.area(2.5), math.pi * 6.25)
    
    def test_area_zero(self):
        """Тест площади круга с нулевым радиусом"""
        self.assertEqual(circle.area(0), 0)
    
    def test_area_negative(self):
        """Тест площади круга с отрицательным радиусом"""
        # Ожидаем корректное математическое поведение
        self.assertAlmostEqual(circle.area(-5), math.pi * 25)
    
    def test_perimeter_normal(self):
        """Тест периметра окружности с нормальными значениями"""
        self.assertAlmostEqual(circle.perimeter(1), 2 * math.pi)
        self.assertAlmostEqual(circle.perimeter(5), 2 * math.pi * 5)
        self.assertAlmostEqual(circle.perimeter(2.5), 2 * math.pi * 2.5)
    
    def test_perimeter_zero(self):
        """Тест периметра окружности с нулевым радиусом"""
        self.assertEqual(circle.perimeter(0), 0)
    
    def test_perimeter_negative(self):
        """Тест периметра окружности с отрицательным радиусом"""
        # Ожидаем корректное математическое поведение
        self.assertAlmostEqual(circle.perimeter(-5), 2 * math.pi * -5)

if __name__ == '__main__':
    unittest.main()