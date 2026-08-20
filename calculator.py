def show_menu():
    print("\n" + "=" * 45)
    print("          🧮 CODSOFT CALCULATOR")
    print("=" * 45)
    print("1. Addition       (+)")
    print("2. Subtraction    (-)")
    print("3. Multiplication (*)")
    print("4. Division       (/)")
    print("5. Exit")
    print("=" * 45)


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("❌ Please enter a valid number.")


def calculator():
    while True:
        show_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "5":
            print("\nThank you for using CodSoft Calculator! 👋")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("❌ Invalid choice. Please select 1-5.")
            continue

        # Get two numbers
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        # Perform calculation
        if choice == "1":
            result = num1 + num2
            operator = "+"

        elif choice == "2":
            result = num1 - num2
            operator = "-"

        elif choice == "3":
            result = num1 * num2
            operator = "×"

        else:
            if num2 == 0:
                print("❌ Cannot divide by zero.")
                continue

            result = num1 / num2
            operator = "÷"

        # Display result
        print("\n" + "-" * 45)
        print(f"       {num1:g} {operator} {num2:g} = {result:g}")
        print("-" * 45)


if __name__ == "__main__":
    calculator()