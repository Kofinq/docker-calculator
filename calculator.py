import argparse
import sys


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def main():
    parser = argparse.ArgumentParser(description="Simple calculator")
    parser.add_argument("num1", nargs="?", type=float)
    parser.add_argument("operator", nargs="?", choices=["+", "-", "*", "/"])
    parser.add_argument("num2", nargs="?", type=float)
    args = parser.parse_args()

    if args.num1 is not None and args.operator is not None and args.num2 is not None:
        num1 = args.num1
        op = args.operator
        num2 = args.num2
    elif sys.stdin.isatty():
        print("Simple Calculator")
        print("Operations: +, -, *, /")
        try:
            num1 = float(input("Enter first number: "))
            op = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))
        except EOFError:
            print("Input cancelled.")
            return 1
    else:
        # Non-interactive default
        num1 = 2.0
        op = "+"
        num2 = 3.0

    try:
        if op == '+':
            result = add(num1, num2)
        elif op == '-':
            result = subtract(num1, num2)
        elif op == '*':
            result = multiply(num1, num2)
        elif op == '/':
            result = divide(num1, num2)
        else:
            raise ValueError("Invalid operator")

        print(f"Result: {result}")
        return 0
    except ValueError as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())