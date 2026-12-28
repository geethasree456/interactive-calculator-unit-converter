"""
Project 01: Interactive Calculator & Unit Converter
A beginner-friendly command-line Python application.
"""

# Conversion factors are kept together so they are easy to update.
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}

# Example currency rates relative to 1 Indian Rupee (INR).
# These are sample rates for learning, not live exchange rates.
CURRENCY_RATES_IN_INR = {
    "INR": 1.0,
    "USD": 0.0120,
    "EUR": 0.0110,
    "GBP": 0.0094,
}


def read_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        value = input(prompt).strip()
        try:
            return float(value)
        except ValueError:
            print("Invalid input. Please enter a number, such as 12 or 3.5.")


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers safely."""
    if b == 0:
        return None
    return a / b


def km_to_miles(kilometres):
    """Convert kilometres to miles."""
    return kilometres * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def kg_to_pounds(kilograms):
    """Convert kilograms to pounds."""
    return kilograms * CONVERSION_FACTORS["kg_to_pounds"]


def convert_currency(amount, from_currency, to_currency):
    """Convert using the sample rates stored relative to INR."""
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in CURRENCY_RATES_IN_INR:
        return None
    if to_currency not in CURRENCY_RATES_IN_INR:
        return None

    amount_in_inr = amount / CURRENCY_RATES_IN_INR[from_currency]
    return amount_in_inr * CURRENCY_RATES_IN_INR[to_currency]


def arithmetic_menu():
    """Ask for two numbers and perform the selected arithmetic operation."""
    print("\n--- Arithmetic ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Choose an operation (1-4): ").strip()
    if choice not in ("1", "2", "3", "4"):
        print("Please choose an option from 1 to 4.")
        return

    first = read_number("Enter the first number: ")
    second = read_number("Enter the second number: ")

    if choice == "1":
        result = add(first, second)
    elif choice == "2":
        result = subtract(first, second)
    elif choice == "3":
        result = multiply(first, second)
    else:
        result = divide(first, second)
        if result is None:
            print("Cannot divide by zero. Please try again.")
            return

    print("Result:", result)


def unit_conversion_menu():
    """Display and perform the supported unit conversions."""
    print("\n--- Unit Conversion ---")
    print("1. Kilometres to Miles")
    print("2. Celsius to Fahrenheit")
    print("3. Kilograms to Pounds")

    choice = input("Choose a conversion (1-3): ").strip()
    if choice == "1":
        value = read_number("Enter kilometres: ")
        print(f"{value:g} km = {km_to_miles(value):.4f} miles")
    elif choice == "2":
        value = read_number("Enter Celsius: ")
        print(f"{value:g} °C = {celsius_to_fahrenheit(value):.2f} °F")
    elif choice == "3":
        value = read_number("Enter kilograms: ")
        print(f"{value:g} kg = {kg_to_pounds(value):.4f} pounds")
    else:
        print("Please choose a conversion from 1 to 3.")


def currency_conversion_menu():
    """Convert currencies using the sample rates in CURRENCY_RATES_IN_INR."""
    print("\n--- Currency Conversion ---")
    print("Supported currencies: INR, USD, EUR, GBP")
    amount = read_number("Enter amount: ")
    from_currency = input("Convert from (INR/USD/EUR/GBP): ").strip().upper()
    to_currency = input("Convert to (INR/USD/EUR/GBP): ").strip().upper()

    result = convert_currency(amount, from_currency, to_currency)
    if result is None:
        print("Unsupported currency. Please use INR, USD, EUR or GBP.")
    else:
        print(f"{amount:.2f} {from_currency} = {result:.2f} {to_currency}")
        print("Note: These are sample learning rates, not live exchange rates.")


def main():
    """Run the application until the user chooses to quit."""
    while True:
        print("\n======================================")
        print(" INTERACTIVE CALCULATOR & UNIT CONVERTER")
        print("======================================")
        print("1. Addition / Subtraction / Multiplication / Division")
        print("2. Unit Conversion")
        print("3. Currency Conversion")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            arithmetic_menu()
        elif choice == "2":
            unit_conversion_menu()
        elif choice == "3":
            currency_conversion_menu()
        elif choice == "4":
            print("Thank you for using the calculator. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
