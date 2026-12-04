
# Named constants
ABSOLUTE_ZERO_F = -459.67
ABSOLUTE_ZERO_C = -273.15


def main():
    print("Temperature Conversion")
    print("F. Fahrenheit to Celsius")
    print("C. Celsius to Fahrenheit")
    print("Q. Quit")

    while (choice := input("Enter your choice: ").upper()) != "Q":

        if choice == "F":
            temperature = float(input("Enter Fahrenheit: "))

            if temperature >= ABSOLUTE_ZERO_F:
                result = fahrenheit_to_celsius(temperature)
                print(f"Celsius: {result:.2f}")
            else:
                print("Error: Below absolute zero.")

        elif choice == "C":
            temperature = float(input("Enter Celsius: "))

            if temperature >= ABSOLUTE_ZERO_C:
                result = celsius_to_fahrenheit(temperature)
                print(f"Fahrenheit: {result:.2f}")
            else:
                print("Error: Below absolute zero.")

        else:
            print("Invalid choice.")

    print("Program ended.")


# Convert Fahrenheit to Celsius
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


# Convert Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    main()
