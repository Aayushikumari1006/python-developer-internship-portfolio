
# Simple Calculator


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def division(a, b):
    """Return the division result while handling division by zero."""
    try:
        return a / b
    except ZeroDivisionError:
        print("❌ Error: Cannot divide by zero.")
        return None


def get_number(prompt):
    """Take and validate numeric input from the user."""
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")


def get_choice():
    """Take and validate menu choice from 1 to 5."""
    while True:
        try:
            choice = int(input("Enter choice (1-5): "))

            if choice in range(1, 6):
                return choice

            print("❌ Please select between 1 and 5.")

        except ValueError:
            print("❌ Invalid choice. Enter a number between 1 and 5.")


# Main application loop
while True:

    print("\n===================================")
    print("       SIMPLE CALCULATOR")
    print("===================================")

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    operation = get_choice()

    # Exit the calculator
    if operation == 5:
        print("\nThank you for using Calculator!")
        break

    # Take user inputs
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    # Perform selected operation
    if operation == 1:
        print(f"\n✅ Result: {add(num1, num2)}")

    elif operation == 2:
        print(f"\n✅ Result: {subtract(num1, num2)}")

    elif operation == 3:
        print(f"\n✅ Result: {multiply(num1, num2)}")

    elif operation == 4:
        result = division(num1, num2)

        if result is not None:
            print(f"\n✅ Result: {result}")

    # Ask whether to continue
    while True:
        again = input("\nDo you want another calculation? (Y/N): ").upper()

        if again in ["Y", "N"]:
            break

        print("❌ Please enter Y or N.")

    if again == "N":
        print("\nThank you for using Calculator!")
        break

