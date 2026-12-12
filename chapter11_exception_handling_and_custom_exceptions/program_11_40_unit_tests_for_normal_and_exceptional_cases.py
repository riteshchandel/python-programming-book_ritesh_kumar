import unittest

def check_percentage(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("percentage must be a number")
    if not 0 <= value <= 100:
        raise ValueError(f"percentage must be 0-100, got {value}")
    return value

class TestPercentage(unittest.TestCase):
    def test_boundaries_accepted(self):
        for v in (0, 100, 55.5):
            self.assertEqual(check_percentage(v), v)

    def test_out_of_range(self):
        for v in (-0.1, 100.01):
            with self.assertRaises(ValueError):
                check_percentage(v)

    def test_message(self):
        with self.assertRaisesRegex(ValueError, "got 140"):
            check_percentage(140)

    def test_wrong_types(self):
        for v in ("50", None, True):
            with self.assertRaises(TypeError):
                check_percentage(v)

unittest.main(argv=["percent"], verbosity=2, exit=False)
