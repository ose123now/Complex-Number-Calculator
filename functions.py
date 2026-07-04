import math


def r_and_theta_calculation(x, y):
    # Cartesian to Polar
    if x == 0 and y == 0:
        r = 0
        theta = 0  # Default to 0° when undefined
    else:
        r = round(math.sqrt(x ** 2 + y ** 2), 2)
        theta = math.degrees(math.atan2(y, x)) % 360  # Normalize theta to [0, 360)
    return [r, theta]


def input_values2():
    # Input Cartesian values
    x = float(input("Enter the x value: "))
    y = float(input("Enter the y value: "))
    return [x, y]


def degrees(theta, r):
    # Display polar form with degrees and minutes
    degree = int(theta)
    minute = round((theta - degree) * 60)

    if minute == 0:
        print(f"{r} < {degree}°")
    else:
        print(f"{r} < {degree}° {minute}'")


def x_and_y_calculation(r, theta):
    # Polar to Cartesian
    x = round(r * math.cos(math.radians(theta)), 2)
    y = round(r * math.sin(math.radians(theta)), 2)
    return [x, y]


def input_values1():
    # Input polar form values
    r = float(input("Enter the value of r: "))
    theta = float(input("Enter the angle in degrees: "))
    return [r, theta]


def power_calculation(r, theta):
    # Calculate the power of a complex number in polar form
    power = float(input("Enter the power: "))
    r = round(r ** power, 2)
    theta = (theta * power) % 360
    return [r, theta]


def y_sign(x, y):
    # Display complex number in Cartesian form with signs
    if y >= 0:
        sign = "+"
    else:
        sign = "-"

    if y == 0 and x != 0:
        print(f"z = {x} (This is a real number)")
    elif x == 0 and y != 0:
        print(f"z = {sign}j{abs(y)} (This is an imaginary number)")
    else:
        print(f"z = {x} {sign} j{abs(y)}")
