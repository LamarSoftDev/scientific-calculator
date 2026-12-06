import time
from calculator import operations as ops

def basic_math():
    mode = input("Would you like +, -, *, or /? ").strip()
    if mode not in ("+", "-", "*", "/"):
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
            if mode == "+":
                result = ops.add(variable_a, variable_b)
            elif mode == "-":
                result = ops.subtract(variable_a, variable_b)
            elif mode == "*":
                result = ops.multiply(variable_a, variable_b)
            elif mode == "/":
                result = ops.divide(variable_a, variable_b)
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
    while True:
        print("\nTrigonometry Mode")
        print("1. sin")
        print("2. cos")
        print("3. tan")
        print("4. asin")
        print("5. acos")
        print("6. atan")
        print("0. Back to Main Menu")

        try:
            mode = int(input("Please select a trig mode: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if mode == 0:
            print("Returning to Main Menu")
            break
        elif mode not in (1, 2, 3, 4, 5, 6):
            print("Invalid Selection. Please Try Again")
            continue

        try:
            if mode in (1, 2, 3):
                x = float(input("Enter angle in degrees: "))
            elif mode in (4, 5):
                x = float(input("Enter value (-1 to 1): "))
            else:
                x = float(input("Enter value: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        try:
            if mode == 1:
                result = ops.trig_sin(x)
                print(f"sin({x}°) = {result:.4f}")
            elif mode == 2:
                result = ops.trig_cos(x)
                print(f"cos({x}°) = {result:.4f}")
            elif mode == 3:
                result = ops.trig_tan(x)
                print(f"tan({x}°) = {result:.4f}")
            elif mode == 4:
                rad, deg = ops.trig_asin(x)
                print(f"asin({x}) = {rad:.4f} radians ({deg:.2f}°)")
            elif mode == 5:
                rad, deg = ops.trig_acos(x)
                print(f"acos({x}) = {rad:.4f} radians ({deg:.2f}°)")
            elif mode == 6:
                rad, deg = ops.trig_atan(x)
                print(f"atan({x}) = {rad:.4f} radians ({deg:.2f}°)")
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
    while True:
        print("\nWe offer")
        print("1. Basic Math")
        print("2. Square Root")
        print("3. Area of Triangle")
        print("4. Area of Square")
        print("5. Trigonometric Functions")
        print("6. Floor")
        print("7. Ceiling")
        print("8. Power")
        print("9. Logarithm")
        print("0. Exit")

        try:
            mode = int(input("Please select a mode: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if mode == 1:
            basic_math()
        elif mode == 2:
            squareroot()
        elif mode == 3:
            aot_details()
        elif mode == 4:
            square_details()
        elif mode == 5:
            trig_mode()
        elif mode == 6:
            floor()
        elif mode == 7:
            ceiling()
        elif mode == 8:
            power()
        elif mode == 9:
            log()
        elif mode == 0:
            print("Goodbye")
            break
        else:
            print("Invalid Selection. Please Try Again")


def start_calculator(delay=1):
    print("Welcome To The Calculator!!!!")
    try:
        time.sleep(delay)
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye")


if __name__ == "__main__":
    start_calculator()
