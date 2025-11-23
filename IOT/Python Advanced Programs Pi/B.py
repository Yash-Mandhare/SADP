# b) Program to handle Divide by Zero exception

try:
    a = float(input("Enter numerator: "))
    b = float(input("Enter denominator: "))
    result = a / b
    print("Result =", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
