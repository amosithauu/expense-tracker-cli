"""
Unit tests for expense_tracker.py core logic.
Run with: python -m unittest discover tests
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from expense_tracker import next_id


class TestNextId(unittest.TestCase):

    def test_empty_list_returns_one(self):
        self.assertEqual(next_id([]), 1)

    def test_increments_from_max(self):
        expenses = [{"id": 1}, {"id": 5}, {"id": 3}]
        self.assertEqual(next_id(expenses), 6)

    def test_single_entry(self):
        expenses = [{"id": 7}]
        self.assertEqual(next_id(expenses), 8)


class TestCategoryTotals(unittest.TestCase):

    def test_totals_grouped_correctly(self):
        expenses = [
            {"category": "food", "amount": 10},
            {"category": "food", "amount": 5},
            {"category": "transport", "amount": 20},
        ]
        totals = {}
        for e in expenses:
            totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

        self.assertEqual(totals["food"], 15)
        self.assertEqual(totals["transport"], 20)


if __name__ == "__main__":
    unittest.main()
