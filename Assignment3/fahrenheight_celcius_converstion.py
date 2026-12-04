
# Named constants
ABSOLUTE_ZERO_F = -459.67
ABSOLUTE_ZERO_C = -273.15

# Display conversion options
print("Temperature Conversion")
print("1. Fahrenheit to Celsius")
print("2. Celsius to Fahrenheit")

# Input
choice = input("Enter your choice (1 or 2): ")

# Process and output
if choice == "1":
    fahrenheit = float(input("Enter Fahrenheit temperature: "))

    if fahrenheit >= ABSOLUTE_ZERO_F:
        celsius = (fahrenheit - 32) * 5 / 9
        print(f"Celsius temperature: {celsius:.2f}")
    else:
        print("Invalid temperature. Below absolute zero.")

elif choice == "2":
    celsius = float(input("Enter Celsius temperature: "))

    if celsius >= ABSOLUTE_ZERO_C:
        fahrenheit = celsius * 9 / 5 + 32
        print(f"Fahrenheit temperature: {fahrenheit:.2f}")
    else:
        print("Invalid temperature. Below absolute zero.")

else:
    print("Invalid conversion choice.")
