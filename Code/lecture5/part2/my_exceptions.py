import warnings

number1 = int(input("Please enter the first number: "))
number2 = int(input("Please enter the second number: "))

try:
    result = number1 / number2
except ZeroDivisionError:
    warnings.warn("Division by zero encountered. Setting result to none")
    result = None

print(f"Result is: {result}")