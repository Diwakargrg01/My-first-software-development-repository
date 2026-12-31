# Automated tests for expenses.py
import os
import tempfile
import unittest

from expenses import create_expense, get_category_totals, get_total, load_expenses, save_expenses


class TestExpenses(unittest.TestCase):

    def setUp(self):
        # Sample expenses used by the tests
        self.expenses = [
            create_expense("01/02/2026", "Lunch", "Food", "6.50"),
            create_expense("02/02/2026", "Bus ticket", "Travel", "2.80"),
            create_expense("03/02/2026", "Dinner", "Food", "12"),
        ]

    def test_create_expense(self):
        expense = create_expense("1/2/2026", "  Lunch ", "Food", "6.5")
        self.assertEqual(expense["date"], "01/02/2026")
        self.assertEqual(expense["description"], "Lunch")
        self.assertEqual(expense["amount"], 6.5)

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            create_expense("31/02/2026", "Lunch", "Food", "5")

    def test_empty_description(self):
        with self.assertRaises(ValueError):
            create_expense("01/02/2026", "  ", "Food", "5")

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            create_expense("01/02/2026", "Lunch", "Unknown", "5")

    def test_invalid_amounts(self):
        for amount in ["abc", "", "0", "-5", "nan", "1000001"]:
            with self.assertRaises(ValueError):
                create_expense("01/02/2026", "Lunch", "Food", amount)

    def test_total(self):
        self.assertEqual(get_total(self.expenses), 21.3)
        self.assertEqual(get_total([]), 0)

    def test_category_totals(self):
        self.assertEqual(get_category_totals(self.expenses), {"Food": 18.5, "Travel": 2.8})

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            file_name = os.path.join(folder, "test.csv")
            save_expenses(file_name, self.expenses)
            self.assertEqual(load_expenses(file_name), self.expenses)

    def test_load_missing_file(self):
        self.assertEqual(load_expenses("missing_file.csv"), [])


if __name__ == "__main__":
    unittest.main()
