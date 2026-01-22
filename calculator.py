def add(a=0, b=0):
    """
    Add two numbers.

    :param a: first number (default 0)
    :param b: second number (default 0)
    :return: sum of a and b
    """
    return a + b


def subtract(a=0, b=0):
    """
    Subtract second number from first.

    :param a: first number (default 0)
    :param b: second number (default 0)
    :return: difference (a - b)
    """
    return a - b


def multiply(a=1, b=1):
    """
    Multiply two numbers.

    :param a: first number (default 1)
    :param b: second number (default 1)
    :return: product of a and b
    """
    return a * b


def divide(a=1, b=1):
    """
    Divide first number by second.

    :param a: numerator (default 1)
    :param b: denominator (default 1)
    :return: quotient or error message if divide by zero
    """
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b


def get_user_choice():
    """
    Display menu and get user choice.

    :return: integer choice
    """
    print("\n===== Simple Calculator =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    return int(input("Enter your choice (1-5): "))


def get_numbers():
    """
    Ask user for two numeric inputs.

    :return: tuple of two floats
    """
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    return num1, num2


def main():
    """
    Main function to run the calculator.
    """
    while True:
        choice = get_user_choice()
        
        if choice == 5:
            print("Exiting calculator. Goodbye!")
            break

        if choice in (1, 2, 3, 4):
            x, y = get_numbers()

            if choice == 1:
                print(f"Result: {add(x, y)}")
            elif choice == 2:
                print(f"Result: {subtract(x, y)}")
            elif choice == 3:
                print(f"Result: {multiply(x, y)}")
            elif choice == 4:
                print(f"Result: {divide(x, y)}")

        else:
            print("Invalid choice! Please choose a number between 1 and 5.")


if __name__ == "__main__":
    main()
