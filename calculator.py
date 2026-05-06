def calculator():
    print("Simple Calculator")
    print("-----------------")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    operator = input("Enter operator (+, -, *, /): ").strip()

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            print("Error: Division by zero")
            return
        result = num1 / num2
    else:
        print("Invalid operator. Use +, -, *, or /.")
        return

    print(f"Result: {result}")


if __name__ == "__main__":
    calculator()
