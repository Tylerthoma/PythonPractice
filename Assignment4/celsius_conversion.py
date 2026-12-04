
# Named constant
ABSOLUTE_ZERO = -273.15

# Input and validation
celsius_limit = int(input("Enter a Celsius temperature: "))

while celsius_limit < ABSOLUTE_ZERO:
    print("Error: Temperature is below absolute zero.")
    celsius_limit = int(input("Enter a Celsius temperature: "))

# Display column headings
print("Celsius\tFahrenheit")
print("----------------------")

# Determine the direction of conversion
if celsius_limit >= 0:
    step = 1
else:
    step = -1

# Process and output
for celsius in range(0, celsius_limit + step, step):
    fahrenheit = celsius * 9 / 5 + 32
    print(f"{celsius}\t{fahrenheit:.2f}")
