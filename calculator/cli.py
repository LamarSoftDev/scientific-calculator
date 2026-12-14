import time
from calculator import operations as ops

def basic_math():    
    operations = {
        '+': ops.add,
        '-': ops.subtract,
        '*': ops.multiply,
        '/': ops.divide
    }
    mode = input("Would you like +, -, *, or /? ").strip()
    operation = operations.get(mode)
    if operation is None:
        print("Invalid operation.")
        return
    try:
        num = int(input("How many problems will you be working on? "))
    except ValueError:
        print("Invalid number.")
        return
    if num <= 0:
        print("Number must be greater than zero.")
        return

    count = 1
    while count <= num:
        try:
            variable_a = float(input("Enter the first value: "))
            variable_b = float(input("Enter the second value: "))
        except ValueError:
            print("Invalid number.")
            continue

        try:
            result = operation(variable_a, variable_b)
        except ZeroDivisionError as err:
            print(f"Error: {err}")
            continue

        print(f"{count}. {variable_a} {mode} {variable_b} = {result:.3f}")
        count += 1


def squareroot():
    print("Square Root Mode")
    try:
        num = int(input("How many roots are you taking: "))
    except ValueError:
        print("Invalid number.")
        return
    if num <= 0:
        print("Value must be greater than zero.")
        return

    count = 1
    while count <= num:
        try:
            variable = float(input("Enter value: "))
        except ValueError:
            print("Invalid number.")
            continue

        try:
            result = ops.square_root(variable)
        except ValueError as err:
            print(err)
            continue

        print(f"{count}. The root of {variable} is {result:.3f}\n")
        count += 1


def aot_details():
    print("The formula to find the area of a triangle is (1/2) * base * height.")
    try:
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
    except ValueError:
        print("Invalid number.")
        return

    try:
        area = ops.area_of_triangle(b, h)
    except ValueError as err:
        print(err)
        return

    print(f"The area is {area:.3f}")


def square_details():
    print("The formula to find the area of a square is side * side.")
    try:
        side_length = float(input("Enter length of a side: "))
    except ValueError:
        print("Invalid number.")
        return

    try:
        area = ops.area_of_square(side_length)
    except ValueError as err:
        print(err)
        return

    print(f"The area of the square is {area:.3f}")


def trig_mode():
    trig_options = {
        1: ("sin", "Enter the angle in degrees: ", ops.trig_sin, False),
        2: ("cos", "Enter the angle in degrees: ", ops.trig_cos, False),
        3: ("tan", "Enter the angle in degrees: ", ops.trig_tan, False),
        4: ("asin", "Enter the value: ", ops.trig_asin, True),
        5: ("acos", "Enter the value: ", ops.trig_acos, True),
        6: ("atan", "Enter the value: ", ops.trig_atan, True)
    }
    while True:
        print("\nTrigonometry Mode")
        for key, (name, _, _, _) in trig_options.items():
            print(f"{key}. {name}")
        print("0. Back to Main Menu")

        try:
            mode = int(input("Please select a trig mode: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if mode == 0:
            print("Returning to Main Menu")
            break

        selection = trig_options.get(mode)
        if selection is None:
            print("Invalid Selection. Please try again")
            continue

        name, prompt, func, is_inverse = selection
    

        try:
            x = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        try:
            if is_inverse:
                rad, deg = func(x)
                print(f"{name}({x}) = {rad:.4f} radians ({deg:.2f}°)")
            else:
                result = func(x)
                print(f"{name}({x}°) = {result:.4f}")
        except ValueError as err:
            print(f"Error: {err}")


def floor():
    print("Floor Mode")
    try:
        num_val = float(input("Enter value: "))
    except ValueError:
        print("Invalid input.")
        return
    print(ops.floor_value(num_val))


def ceiling():
    print("Ceiling Mode")
    try:
        num_val = float(input("Enter value: "))
    except ValueError:
        print("Invalid input.")
        return
    print(ops.ceiling_value(num_val))


def power():
    try:
        num_input = float(input("Enter number being raised: "))
        power_input = float(input("Enter number to raise by: "))
        result = ops.power_value(num_input, power_input)
    except (ValueError, OverflowError):
        print("Invalid value.")
        return
    print(result)


def log():
    try:
        x = float(input("Enter value to take log of: "))
        base = float(input("Enter base value: "))
    except ValueError:
        print("Invalid number.")
        return

    try:
        result = ops.logarithm(x, base)
    except ValueError as err:
        print(err)
        return

    print(f"{result:.3f}")


def main_menu():
    menu_options = {
        1: ("Basic Math", basic_math),
        2: ("Square Root", squareroot),
        3: ("Area of Triangle", aot_details),
        4: ("Area of Square", square_details),
        5: ("Trigonometric Functions", trig_mode),
        6: ("Floor", floor),
        7: ("Ceiling", ceiling),
        8: ("Power", power),
        9: ("Logarithm", log)    
    }
    while True:
        print("\nWe offer")
        for key, (label, _) in menu_options.items():
            print(f"{key}. {label}")
        print("0. Exit")

        try:
            mode = int(input("Please select a mode: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if mode == 0:
            print("Goodbye")
            break
        selection = menu_options.get(mode)
        if selection is None:
            print("Invalid Selection. Please try again")
            continue
        
        _, handler = selection
        handler()


def start_calculator(delay=1):
    print("Welcome To The Calculator!!!!")
    try:
        time.sleep(delay)
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye")


if __name__ == "__main__":
    start_calculator()
