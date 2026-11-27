"""Run tests with: python -m unittest -v"""
import unittest
from employee_service import EmployeeService

class EmployeeServiceTests(unittest.TestCase):
    def setUp(self):
        self.service = EmployeeService()

    def test_add_and_list_employee(self):
        self.service.add_employee("E101", "Asha", "Engineering")
        self.assertEqual(self.service.list_employees()[0]["name"], "Asha")

    def test_duplicate_id_is_rejected(self):
        self.service.add_employee("E101", "Asha", "Engineering")
        with self.assertRaises(ValueError):
            self.service.add_employee("E101", "Ravi", "Finance")

    def test_search_is_case_insensitive(self):
        self.service.add_employee("E101", "Asha Sharma", "Engineering")
        self.assertEqual(len(self.service.search_employees("asha")), 1)

    def test_update_department(self):
        self.service.add_employee("E101", "Asha", "Engineering")
        updated = self.service.update_department("E101", "Platform")
        self.assertEqual(updated["department"], "Platform")

    def test_delete_employee(self):
        self.service.add_employee("E101", "Asha", "Engineering")
        self.assertTrue(self.service.delete_employee("E101"))
        self.assertEqual(self.service.list_employees(), [])

    def test_blank_name_is_rejected(self):
        with self.assertRaises(ValueError):
            self.service.add_employee("E102", " ", "Finance")

    def test_calculate_annual_bonus_for_excellent_rating(self):
        bonus = self.service.calculate_annual_bonus(50000, "Excellent")
        self.assertEqual(bonus, 10000)

    def test_calculate_annual_bonus_for_good_rating(self):
        bonus = self.service.calculate_annual_bonus(50000, "Good")
        self.assertEqual(bonus, 5000)

    def test_calculate_annual_bonus_for_average_rating(self):
        bonus = self.service.calculate_annual_bonus(50000, "Average")
        self.assertEqual(bonus, 2500)

    def test_calculate_annual_bonus_for_poor_rating(self):
        bonus = self.service.calculate_annual_bonus(50000, "Poor")
        self.assertEqual(bonus, 0)

    def test_calculate_annual_bonus_for_salary_one(self):
        bonus = self.service.calculate_annual_bonus(1, "Excellent")
        self.assertEqual(bonus, 0.2)

    def test_calculate_annual_bonus_for_very_large_salary(self):
        bonus = self.service.calculate_annual_bonus(1000000000, "Good")
        self.assertEqual(bonus, 100000000)

    def test_calculate_annual_bonus_rejects_zero_salary(self):
        with self.assertRaises(ValueError):
            self.service.calculate_annual_bonus(0, "Excellent")

    def test_calculate_annual_bonus_rejects_negative_salary(self):
        with self.assertRaises(ValueError):
            self.service.calculate_annual_bonus(-1000, "Good")

    def test_calculate_annual_bonus_rejects_invalid_rating(self):
        with self.assertRaises(ValueError):
            self.service.calculate_annual_bonus(50000, "Outstanding")

    def test_calculate_annual_bonus_rejects_empty_rating(self):
        with self.assertRaises(ValueError):
            self.service.calculate_annual_bonus(50000, " ")

if __name__ == "__main__":
    unittest.main()