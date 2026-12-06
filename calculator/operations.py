import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def square_root(value):
    if value < 0:
        raise ValueError("Value must be 0 or greater.")
    return math.sqrt(value)


def area_of_triangle(base, height):
    if base <= 0 or height <= 0:
        raise ValueError("Base and height must be greater than 0.")
    return 0.5 * base * height


def area_of_square(side_length):
    if side_length <= 0:
        raise ValueError("Side length must be greater than 0.")
    return side_length * side_length


def trig_sin(degrees):
    return math.sin(math.radians(degrees))


def trig_cos(degrees):
    return math.cos(math.radians(degrees))


def trig_tan(degrees):
    return math.tan(math.radians(degrees))


def trig_asin(value):
    if not -1 <= value <= 1:
        raise ValueError("asin input must be between -1 and 1.")
    rad = math.asin(value)
    return rad, math.degrees(rad)


def trig_acos(value):
    if not -1 <= value <= 1:
        raise ValueError("acos input must be between -1 and 1.")
    rad = math.acos(value)
    return rad, math.degrees(rad)


def trig_atan(value):
    rad = math.atan(value)
    return rad, math.degrees(rad)


def floor_value(value):
    return math.floor(value)


def ceiling_value(value):
    return math.ceil(value)


def power_value(base, exponent):
    return math.pow(base, exponent)


def logarithm(value, base):
    if value <= 0:
        raise ValueError("Value must be greater than 0.")
    if base <= 0 or base == 1:
        raise ValueError("Base must be greater than 0 and cannot equal 1.")
    return math.log(value, base)
