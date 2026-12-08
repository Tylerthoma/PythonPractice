
from pathlib import Path

MIN_CELSIUS = 0
MAX_CELSIUS = 50

TEMPERATURE_FILE = Path(__file__).resolve().parent / "temperature_forloop.txt"


def main():
    celsius = get_celsius()

    fahrenheit_forloop = find_match_forloop(celsius)
    print(f"For-loop search result:   {fahrenheit_forloop}")

    if fahrenheit_forloop is not None:
        print(f"Match found: {celsius} Celsius is {fahrenheit_forloop:.2f} Fahrenheit.")
    else:
        fahrenheit = (celsius * 1.8) + 32
        if append_record(celsius, fahrenheit):
            print(f"No match found. New record added: {celsius} Celsius = {fahrenheit:.2f} Fahrenheit.")


def get_celsius():
    good_value_received = False

    while not good_value_received:
        celsius_text = input(f"Enter a celsius degree ({MIN_CELSIUS}-{MAX_CELSIUS}): ")

        try:
            celsius = int(celsius_text)

            if celsius < MIN_CELSIUS or celsius > MAX_CELSIUS:
                print(f"Invalid input. Please enter a temperature between {MIN_CELSIUS} and {MAX_CELSIUS}.")
            else:
                good_value_received = True

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    return celsius


def find_match_forloop(celsius):
    try:
        with open(TEMPERATURE_FILE, "r") as infile:
            skip_header(infile)

            for line in infile:
                values = line.split()

                if len(values) == 2:
                    file_celsius = int(values[0])
                    file_fahrenheit = float(values[1])

                    if file_celsius == celsius:
                        return file_fahrenheit

    except FileNotFoundError:
        print("Temperature file not found.")

    except ValueError:
        print("Invalid data found in the temperature file.")

    except OSError as error:
        print(f"Could not read the data file: {error}")

    return None


def skip_header(infile):
    infile.readline()
    infile.readline()


def append_record(celsius, fahrenheit):
    try:
        new_file = not TEMPERATURE_FILE.exists()

        with open(TEMPERATURE_FILE, "a") as outfile:
            if new_file:
                outfile.write(" Celsius\t\tFahrenheit\n")
                outfile.write("--------------------------------\n")

            outfile.write(f"{celsius:>8}\t\t{fahrenheit:>8.2f}\n")

        return True

    except OSError as error:
        print(f"Could not write to the data file: {error}")
        return False


if __name__ == "__main__":
    main()
