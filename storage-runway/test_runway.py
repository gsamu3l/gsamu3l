import unittest
from runway import estimate


def check(previous, current, hours=24):
    return estimate(dict(volume="test", capacity_gib=100, previous_gib=previous,
                         current_gib=current, elapsed_hours=hours))[1:]


class TestStorage(unittest.TestCase):
    def test_growth(self):
        self.assertEqual(check(70, 82), ("REVIEW", "36.0 h"))

    def test_boundary(self):
        self.assertEqual(check(70, 80), ("REVIEW", "48.0 h"))

    def test_full_without_growth(self):
        self.assertEqual(check(100, 100), ("FULL", "0 h"))

    def test_decrease(self):
        self.assertEqual(check(75, 50), ("NO GROWTH", "unknown"))

    def test_slow_growth(self):
        self.assertEqual(check(10, 11), ("OK", "2136.0 h"))

    def test_invalid_input(self):
        for args in [(25, 30, 0), (50, 101), (-1, 25), ("NaN", 1)]:
            with self.assertRaises(ValueError):
                check(*args)
