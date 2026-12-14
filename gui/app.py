import tkinter as tk
from tkinter import ttk
from calculator import operations as ops

MODES = {
    "Add (+)": {"inputs": ("First value:", "Second value:"), "func": ops.add, "fmt": "float3"},
    "Subtract (-)": {"inputs": ("First value:", "Second value:"), "func": ops.subtract, "fmt": "float3"},
    "Multiply (*)": {"inputs": ("First value:", "Second value:"), "func": ops.multiply, "fmt": "float3"},
    "Divide (/)": {"inputs": ("First value:", "Second value:"), "func": ops.divide, "fmt": "float3"},
    "Square Root": {"inputs": ("Value:",), "func": ops.square_root, "fmt": "float3"},
    "Area of Triangle": {"inputs": ("Base:", "Height:"), "func": ops.area_of_triangle, "fmt": "float3"},
    "Area of Square": {"inputs": ("Side length:",), "func": ops.area_of_square, "fmt": "float3"},
    "sin": {"inputs": ("Angle (degrees):",), "func": ops.trig_sin, "fmt": "float4"},
    "cos": {"inputs": ("Angle (degrees):",), "func": ops.trig_cos, "fmt": "float4"},
    "tan": {"inputs": ("Angle (degrees):",), "func": ops.trig_tan, "fmt": "float4"},
    "asin": {"inputs": ("Value (-1 to 1):",), "func": ops.trig_asin, "fmt": "inverse_trig"},
    "acos": {"inputs": ("Value (-1 to 1):",), "func": ops.trig_acos, "fmt": "inverse_trig"},
    "atan": {"inputs": ("Value:",), "func": ops.trig_atan, "fmt": "inverse_trig"},
    "Floor": {"inputs": ("Value:",), "func": ops.floor_value, "fmt": "raw"},
    "Ceiling": {"inputs": ("Value:",), "func": ops.ceiling_value, "fmt": "raw"},
    "Power": {"inputs": ("Base:", "Exponent:"), "func": ops.power_value, "fmt": "raw"},
    "Logarithm": {"inputs": ("Value:", "Base:"), "func": ops.logarithm, "fmt": "float3"},
}

def format_result(result, fmt):
    if fmt == "float3":
        return f"{result:.3f}"
    if fmt == "float4":
        return f"{result:.4f}"
    if fmt == "inverse_trig":
        rad, deg = result
        return f"{rad:.4f} rad ({deg:.2f}°)"
    return str(result)

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("420x320")
        self.root.resizable(False, False)

        self.main_frame = ttk.Frame(self.root, padding=16)
        self.main_frame.pack(fill = "both", expand = True)

        title = ttk.Label(
            self.main_frame,
            text = "Scientific Calculator",
            font = ("Segoe UI", 14, "bold"),
        )
        title.pack(pady = (0, 12))

        mode_frame = ttk.Frame(self.main_frame)
        mode_frame.pack(fill="x", pady=(0, 8))

        ttk.Label(mode_frame, text="Mode:", width=16).pack(side="left")
        self.mode_var = tk.StringVar(value="Add (+)")
        self.mode_box = ttk.Combobox(
            mode_frame,
            textvariable=self.mode_var,
            values=list(MODES.keys()),
            state="readonly",
        )
        self.mode_box.pack(side="left", fill="x", expand=True)
        self.mode_box.bind("<<ComboboxSelected>>", self.update_inputs)

        self.inputs_frame = ttk.Frame(self.main_frame)
        self.inputs_frame.pack(fill="x", pady=8)
        self.inputs_frame.columnconfigure(1, weight=1)

        self.label_a = ttk.Label(self.inputs_frame, width=16)
        self.label_a.grid(row=0, column=0, sticky="w", pady=4)
        self.entry_a = ttk.Entry(self.inputs_frame)
        self.entry_a.grid(row=0, column=1, sticky="ew", pady=4)

        self.label_b = ttk.Label(self.inputs_frame, width=16)
        self.label_b.grid(row=1, column=0, sticky="w", pady=4)
        self.entry_b = ttk.Entry(self.inputs_frame)
        self.entry_b.grid(row=1, column=1, sticky="ew", pady=4)

        button_frame = ttk.Frame(self.main_frame)
        button_frame.pack(fill="x", pady=(4, 12))

        ttk.Button(
            button_frame,
            text="Calculate",
            command=self.calculate,
        ).pack(side="left", expand=True, fill="x", padx=(0, 6))

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear,
        ).pack(side="left", expand=True, fill="x", padx=(6, 0))

        self.result_var = tk.StringVar(value="")
        self.result_label = ttk.Label(
            self.main_frame,
            textvariable=self.result_var,
            font=("Segoe UI", 11, "bold"),
            wraplength=380,
        )
        self.result_label.pack(fill="x", pady=(4, 0))

        self.root.bind("<Return>", self.calculate)
        self.update_inputs()

    def update_inputs(self, event = None):
        labels = MODES[self.mode_var.get()]["inputs"]
        self.label_a.config(text = labels[0])

        if len(labels) == 2:
            self.label_b.config(text = labels[1])
            self.label_b.grid()
            self.entry_b.grid()
        else:
            self.label_b.grid_remove()
            self.entry_b.grid_remove()
            self.entry_b.delete(0, tk.END)
        self.result_var.set("")

    def calculate(self, event=None):
        config = MODES[self.mode_var.get()]
        num_inputs = len(config["inputs"])    

        try:
            a = float(self.entry_a.get().strip())
            args = (a, float(self.entry_b.get().strip())) if num_inputs == 2 else (a,)
        except ValueError:
            self.result_label.config(foreground="#b00020")
            self.result_var.set("Error: Please enter valid numbers.")
            return

        try:
            result = config["func"](*args)
        except (ValueError, ZeroDivisionError, OverflowError) as err:
            self.result_label.config(foreground="#b00020")
            self.result_var.set(f"Error: {err}")
            return

        formatted = format_result(result, config["fmt"])
        self.result_label.config(foreground="")
        self.result_var.set(f"Result: {formatted}")

    def clear(self):
        self.entry_a.delete(0, tk.END)
        self.entry_b.delete(0, tk.END)
        self.result_var.set("")
        self.entry_a.focus()

def start_gui():
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    start_gui()