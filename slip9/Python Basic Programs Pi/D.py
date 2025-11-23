# d) Area of a given shape (rectangle, triangle, circle)

import math

shape = input("Enter shape (rectangle / triangle / circle): ").lower()

if shape == "rectangle":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    area = length * width
    print("Area of Rectangle =", area)

elif shape == "triangle":
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))
    area = 0.5 * base * height
    print("Area of Triangle =", area)

elif shape == "circle":
    radius = float(input("Enter radius: "))
    area = math.pi * radius * radius
    print("Area of Circle =", area)

else:
    print("Invalid shape entered!")
