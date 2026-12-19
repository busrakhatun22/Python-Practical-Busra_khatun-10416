# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calculate(choice, a, b=None):
    if choice == "1":
        return a + b
    if choice == "2":
        return a - b
    if choice == "3":
        return a * b
    if choice == "4":
        return a / b
    if choice == "5":
        return a ** b
    if choice == "6":
        if a < 0:
            raise NegativeSqrtError("Cannot find real square root of a negative number.")
        return math.sqrt(a)
    if choice == "7":
        return math.log(a)
    if choice == "8":
        return math.sin(math.radians(a))
    raise ValueError("Invalid menu choice.")


while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1.Add  2.Subtract  3.Multiply  4.Divide  5.Power")
    print("6.Square root  7.Natural log  8.Sine (degrees)  0.Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        print("Calculator closed.")
        break

    try:
        if choice in ("1", "2", "3", "4", "5"):
            first = float(input("Enter first number: "))
            second = float(input("Enter second number: "))
            result = calculate(choice, first, second)
            expression = f"{first} operation {second}"
        elif choice in ("6", "7", "8"):
            first = float(input("Enter number: "))
            result = calculate(choice, first)
            expression = f"Operation {choice} on {first}"
        else:
            raise ValueError("Please select a menu option from 0 to 8.")

        print("Result:", result)
        history.append((expression, result))

    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Error:", error)
    else:
        print("Calculation completed successfully.")
    finally:
        print("Audit status: calculation attempt recorded.")

print("\n===== VALID CALCULATION HISTORY =====")
for expression, result in history:
    print(expression, "=", result)
