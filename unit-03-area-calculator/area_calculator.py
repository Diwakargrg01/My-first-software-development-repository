# Area calculator
import math

print("Area Calculator")
print("1. Circle")
print("2. Rectangle")
print("3. Triangle")

choice = input("Choose a shape (1-3): ")

try:
    if choice == "1":
        radius = float(input("Enter the radius in cm: "))
        area = math.pi * radius ** 2
        print("The area of the circle is", round(area, 2), "square cm")

    elif choice == "2":
        length = float(input("Enter the length in cm: "))
        width = float(input("Enter the width in cm: "))
        area = length * width
        print("The area of the rectangle is", round(area, 2), "square cm")

    elif choice == "3":
        base = float(input("Enter the base in cm: "))
        height = float(input("Enter the height in cm: "))
        area = 0.5 * base * height
        print("The area of the triangle is", round(area, 2), "square cm")

    else:
        print("Please choose 1, 2 or 3.")

except ValueError:
    print("Please enter numbers only.")
