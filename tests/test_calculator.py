import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from calculator import cli, operations as ops


def run_cli(fn, inputs):
    buf = io.StringIO()
    it = iter(inputs)

    def fake_input(prompt=""):
        return next(it)

    with patch("builtins.input", side_effect=fake_input), contextlib.redirect_stdout(buf):
        fn()
    return buf.getvalue()


class TestOperations(unittest.TestCase):
    def test_basic_ops(self):
        self.assertEqual(ops.add(1.5, 2.25), 3.75)
        self.assertEqual(ops.subtract(3, 10), -7)
        self.assertEqual(ops.multiply(2.5, 4), 10.0)
        self.assertEqual(ops.divide(5, 2), 2.5)
        with self.assertRaises(ZeroDivisionError):
            ops.divide(10, 0)

    def test_square_root(self):
        self.assertEqual(ops.square_root(9), 3.0)
        self.assertEqual(ops.square_root(0), 0.0)
        self.assertAlmostEqual(ops.square_root(2.25), 1.5)
        with self.assertRaises(ValueError):
            ops.square_root(-4)

    def test_areas(self):
        self.assertEqual(ops.area_of_triangle(10, 5), 25.0)
        with self.assertRaises(ValueError):
            ops.area_of_triangle(-5, 4)
        self.assertEqual(ops.area_of_square(4), 16.0)
        with self.assertRaises(ValueError):
            ops.area_of_square(0)

    def test_trig(self):
        self.assertAlmostEqual(ops.trig_sin(30), 0.5)
        self.assertAlmostEqual(ops.trig_cos(60), 0.5)
        self.assertAlmostEqual(ops.trig_tan(45), 1.0)
        self.assertAlmostEqual(ops.trig_asin(0.5)[1], 30.0)
        self.assertAlmostEqual(ops.trig_acos(0.5)[1], 60.0)
        self.assertAlmostEqual(ops.trig_atan(1.0)[1], 45.0)
        with self.assertRaises(ValueError):
            ops.trig_asin(2)
        with self.assertRaises(ValueError):
            ops.trig_acos(-1.5)

    def test_floor_ceiling_power_log(self):
        self.assertEqual(ops.floor_value(3.7), 3)
        self.assertEqual(ops.floor_value(-3.2), -4)
        self.assertEqual(ops.ceiling_value(3.2), 4)
        self.assertEqual(ops.ceiling_value(-3.7), -3)
        self.assertEqual(ops.power_value(2, 3), 8.0)
        with self.assertRaises(ValueError):
            ops.power_value(-2, 0.5)
        with self.assertRaises(OverflowError):
            ops.power_value(10, 1000)
        self.assertAlmostEqual(ops.logarithm(8, 2), 3.0)
        self.assertAlmostEqual(ops.logarithm(0.5, 2), -1.0)
        with self.assertRaises(ValueError):
            ops.logarithm(0, 10)
        with self.assertRaises(ValueError):
            ops.logarithm(10, 1)


class TestCLI(unittest.TestCase):
    def test_all_modes_via_main_menu(self):
        output = run_cli(
            cli.main_menu,
            [
                "abc", "99",
                "1", "/", "2", "5", "2", "10", "0", "10", "4",
                "2", "1", "-4", "16",
                "3", "1000", "5",
                "4", "50",
                "5", "1", "30", "4", "2", "4", "0.5", "0",
                "6", "3.7",
                "7", "-3.7",
                "8", "2", "3",
                "9", "8", "2",
                "0",
            ],
        )
        for expected in [
            "Invalid input",
            "Invalid Selection",
            "1. 5.0 / 2.0 = 2.500",
            "Cannot divide by zero",
            "2. 10.0 / 4.0 = 2.500",
            "Value must be 0 or greater",
            "1. The root of 16.0 is 4.000",
            "The area is 2500.000",
            "The area of the square is 2500.000",
            "sin(30.0°) = 0.5000",
            "between -1 and 1",
            "asin(0.5) = 0.5236 radians (30.00°)",
            "Returning to Main Menu",
            "3",
            "-3",
            "8.0",
            "3.000",
            "Goodbye",
        ]:
            self.assertIn(expected, output)


if __name__ == "__main__":
    unittest.main()
