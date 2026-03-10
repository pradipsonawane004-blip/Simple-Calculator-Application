1
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def get_numbers():
    """Safely take numeric input from user"""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1, num2
    except ValueError:
        print("Invalid input! Please enter numeric values.\n")
        return None, None


def show_menu():
    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")


def main():
    while True:
        show_menu()

        choice = input("Select an option (1-5): ")

        if choice == '5':
            print("Exiting calculator. Goodbye!")
            break

        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice! Please select a valid option.\n")
            continue

        num1, num2 = get_numbers()

        if num1 is None:
            continue

        if choice == '1':
            result = add(num1, num2)
            operation = "+"

        elif choice == '2':
            result = subtract(num1, num2)
            operation = "-"

        elif choice == '3':
            result = multiply(num1, num2)
            operation = "*"

        elif choice == '4':
            result = divide(num1, num2)
            operation = "/"

        print(f"\nResult: {num1} {operation} {num2} = {result}")


if __name__ == "__main__":
    main()