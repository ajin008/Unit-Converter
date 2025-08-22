import length_converter
import temperature_converter as temp_converter


def main():
    print("Unit Converter")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Exit")

    while True:
        choice = input("Enter your choice: ")
        try:
            if choice == "5":
                print("stoped!")
                break;
            elif choice in ["1", "2", "3", "4"]:
                value = float(input("enter your value: "))
                if choice == "1":
                    result = length_converter.km_to_miles(value)
                    print(f"{value} km = {result:.2f} miles")
                elif choice == "2":
                    result = length_converter.miles_to_km(value)
                    print(f"{value} miles = {result:.2f} km")
                elif choice == "3":
                    result = temp_converter.celsius_to_fahrenheit(value)
                    print(f"{value}°C = {result:.2f}°F")
                elif choice == "4":
                    result = temp_converter.fahrenheit_to_celsius(value)
                    print(f"{value}°F = {result:.2f}°C")
            else:
                print("invalid choice")
        except ValueError:
            print("invalid choice")


if __name__ == "__main__":
    main()