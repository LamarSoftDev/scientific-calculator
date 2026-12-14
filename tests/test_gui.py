import sys
import tkinter as tk
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from gui.app import CalculatorApp, format_result


class TestFormatResult(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(format_result(2.5, "float3"), "2.500")
        self.assertEqual(format_result(0.5, "float4"), "0.5000")
        self.assertEqual(
            format_result((0.5235987, 30.0), "inverse_trig"),
            "0.5236 rad (30.00°)",
        )
        self.assertEqual(format_result(8.0, "raw"), "8.0")


class TestCalculatorGUI(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError as err:
            self.skipTest(f"Tkinter display unavailable: {err}")
        self.root.withdraw()
        self.app = CalculatorApp(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_two_input_and_one_input_modes(self):
        self.app.mode_var.set("Add (+)")
        self.app.update_inputs()
        self.app.entry_a.insert(0, "5")
        self.app.entry_b.insert(0, "2.5")
        self.app.calculate()
        self.assertEqual(self.app.result_var.get(), "Result: 7.500")

        self.app.mode_var.set("Square Root")
        self.app.update_inputs()
        self.assertEqual(self.app.result_var.get(), "")
        self.app.entry_a.delete(0, tk.END)
        self.app.entry_a.insert(0, "16")
        self.app.calculate()
        self.assertEqual(self.app.result_var.get(), "Result: 4.000")

    def test_trig_and_inverse_trig(self):
        self.app.mode_var.set("sin")
        self.app.update_inputs()
        self.app.entry_a.insert(0, "30")
        self.app.calculate()
        self.assertEqual(self.app.result_var.get(), "Result: 0.5000")

        self.app.mode_var.set("asin")
        self.app.update_inputs()
        self.app.entry_a.delete(0, tk.END)
        self.app.entry_a.insert(0, "0.5")
        self.app.calculate()
        self.assertEqual(self.app.result_var.get(), "Result: 0.5236 rad (30.00°)")

    def test_error_handling_and_clear(self):
        self.app.mode_var.set("Divide (/)")
        self.app.update_inputs()
        self.app.entry_a.insert(0, "10")
        self.app.entry_b.insert(0, "0")
        self.app.calculate()
        self.assertIn("Cannot divide by zero", self.app.result_var.get())

        self.app.entry_a.delete(0, tk.END)
        self.app.entry_a.insert(0, "abc")
        self.app.calculate()
        self.assertIn("valid numbers", self.app.result_var.get())

        self.app.clear()
        self.assertEqual(self.app.entry_a.get(), "")
        self.assertEqual(self.app.entry_b.get(), "")
        self.assertEqual(self.app.result_var.get(), "")


if __name__ == "__main__":
    unittest.main()