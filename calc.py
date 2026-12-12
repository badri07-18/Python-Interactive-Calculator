
# PROJECT 01: INTERACTIVE CALCULATOR & UNIT CONVERTER

def line():
    print("=" * 50)


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


# BASIC CALCULATOR
def calculator():
    line()
    print("          BASIC CALCULATOR")
    line()

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    print("\nChoose operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Enter your choice (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        print("Invalid choice! Try again.")

    if choice == "1":
        result = num1 + num2
        symbol = "+"
    elif choice == "2":
        result = num1 - num2
        symbol = "-"
    elif choice == "3":
        result = num1 * num2
        symbol = "*"
    else:
        if num2 == 0:
            print("Error! Division by zero is not allowed.")
            return
        result = num1 / num2
        symbol = "/"

    print(f"\nResult: {num1} {symbol} {num2} = {result:g}")


# CURRENCY CONVERTER
def currency_converter():
    line()
    print("          CURRENCY CONVERTER")
    line()

    amount = get_number("Enter amount: ")

    while True:
        rate = get_number("Enter exchange rate (1 source = ? target): ")
        if rate > 0:
            break
        print("Exchange rate must be greater than zero.")

    source = input("Enter source currency (e.g. INR): ").upper()
    target = input("Enter target currency (e.g. USD): ").upper()

    result = amount * rate

    print(f"\n{amount:.2f} {source} = {result:.2f} {target}")


# KM TO MILES
def distance_converter():
    line()
    print("          DISTANCE CONVERTER")
    line()

    km = get_number("Enter distance in kilometres: ")

    miles = km * 0.621371

    print(f"\n{km:g} km = {miles:.2f} miles")


# CELSIUS TO FAHRENHEIT
def temperature_converter():
    line()
    print("          TEMPERATURE CONVERTER")
    line()

    celsius = get_number("Enter temperature in Celsius: ")

    fahrenheit = (celsius * 9 / 5) + 32

    print(f"\n{celsius:g}°C = {fahrenheit:.2f}°F")


# MAIN MENU
def main():
    while True:
        line()
        print("       PYTHON SMART CALCULATOR")
        line()

        print("1. Basic Calculator")
        print("2. Currency Converter")
        print("3. Kilometres to Miles")
        print("4. Celsius to Fahrenheit")
        print("5. Exit")

        line()

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            calculator()
        elif choice == "2":
            currency_converter()
        elif choice == "3":
            distance_converter()
        elif choice == "4":
            temperature_converter()
        elif choice == "5":
            print("\nThank you for using Python Smart Calculator!")
            print("Goodbye!")
            break
        else:
            print("\nInvalid choice! Please select 1 to 5.")


# START PROGRAM
if __name__ == "__main__":
    main()
