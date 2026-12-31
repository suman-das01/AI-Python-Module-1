import unittest
from day5_statistics import summarize


class SummaryTest(unittest.TestCase):
    def test_even(self):
        self.assertEqual(summarize([4, 2]), (3, 3))

    def test_outlier(self):
        self.assertEqual(summarize([10, 12, 14, 16, 98]), (30, 14))

    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize([])
