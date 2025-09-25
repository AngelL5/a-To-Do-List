# Calculator CLI App

# Functions for operations
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero not allowed!"
    return a / b

# Main program loop
def calculator():
    print("==== Welcome to CLI Calculator ====")
    print("Operations: +, -, *, /")
    print("Type 'exit' to quit the calculator\n")

    while True:
        # Take first input
        choice = input("Enter operation (+, -, *, /) or 'exit': ").strip()

        if choice.lower() == "exit":
            print("Exiting... Thank you for using CLI Calculator!")
            break

        if choice not in ['+', '-', '*', '/']:
            print("❌ Invalid operation! Try again.\n")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("❌ Invalid input! Please enter numeric values.\n")
            continue

        # Perform calculation
        if choice == '+':
            result = add(num1, num2)
        elif choice == '-':
            result = subtract(num1, num2)
        elif choice == '*':
            result = multiply(num1, num2)
        elif choice == '/':
            result = divide(num1, num2)

        print(f"✅ Result: {result}\n")

# Run the calculator
if __name__ == "__main__":
    calculator()
