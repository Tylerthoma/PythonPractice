
import math


def main():
    print("Geometry Shape Calculator")
    print("1. Area of a circle")
    print("2. Area of a rectangle")
    print("3. Area of a triangle")
    print("4. Quit")

    while (choice := input("Enter your choice: ")) != "4":

        if choice == "1":
            radius = get_positive_value("Enter radius: ")
            area = circle_area(radius)
            print(f"Circle area: {area:.2f}")

        elif choice == "2":
            length = get_positive_value("Enter length: ")
            width = get_positive_value("Enter width: ")
            area = rectangle_area(length, width)
            print(f"Rectangle area: {area:.2f}")

        elif choice == "3":
            base = get_positive_value("Enter base: ")
            height = get_positive_value("Enter height: ")
            area = triangle_area(base, height)
            print(f"Triangle area: {area:.2f}")

        else:
            print("Invalid menu choice.")

    print("Program ended.")


# Validate user input
def get_positive_value(prompt):
    while (value := float(input(prompt))) <= 0:
        print("Error: Value must be positive.")

    return value


# Calculate circle area
def circle_area(radius):
    return math.pi * radius ** 2


# Calculate rectangle area
def rectangle_area(length, width):
    return length * width


# Calculate triangle area
def triangle_area(base, height):
    return base * height / 2


if __name__ == "__main__":
    main()
