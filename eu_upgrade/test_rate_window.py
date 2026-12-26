import unittest

from eu_upgrade.rate_window import SlidingWindowLimiter


class TestRateWindow(unittest.TestCase):
    def test_allows_up_to_limit(self):
        lim = SlidingWindowLimiter(2, 10)
        self.assertTrue(lim.allow("a", 0))
        self.assertTrue(lim.allow("a", 1))

    def test_denies_over_limit(self):
        lim = SlidingWindowLimiter(2, 10)
        lim.allow("a", 0)
        lim.allow("a", 1)
        self.assertFalse(lim.allow("a", 2))

    def test_window_expiry_allows_again(self):
        lim = SlidingWindowLimiter(1, 10)
        self.assertTrue(lim.allow("a", 0))
        self.assertTrue(lim.allow("a", 10))

    def test_keys_are_isolated(self):
        lim = SlidingWindowLimiter(1, 10)
        self.assertTrue(lim.allow("a", 0))
        self.assertTrue(lim.allow("b", 0))

    def test_remaining(self):
        lim = SlidingWindowLimiter(3, 10)
        lim.allow("a", 0)
        self.assertEqual(lim.remaining("a", 5), 2)

    def test_rejects_bad_arguments(self):
        with self.assertRaises(ValueError):
            SlidingWindowLimiter(0, 10)


if __name__ == "__main__":
    unittest.main()
