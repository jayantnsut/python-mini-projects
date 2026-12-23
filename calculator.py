def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return "Error: Zero se divide nahi kar sakte!"
        return a / b
    if op == "%":
        if b == 0:
            return "Error: Zero se modulo nahi kar sakte!"
        return a % b
    if op == "**":
        return a ** b
    return "Invalid operator!"


def main():
    print("Simple Python Calculator")
    print("Operators: +  -  *  /  %  **  (exit likhke band karo)\n")

    while True:
        first = input("First number: ").strip()
        if first.lower() == "exit":
            print("Calculator band. Bye!")
            break

        op = input("Operator (+, -, *, /, %, **): ").strip()
        if op.lower() == "exit":
            print("Calculator band. Bye!")
            break

        second = input("Second number: ").strip()
        if second.lower() == "exit":
            print("Calculator band. Bye!")
            break

        try:
            a = float(first)
            b = float(second)
        except ValueError:
            print("Invalid number! Sirf digits daalo.\n")
            continue

        result = calculate(a, op, b)
        print(f"Result: {result}\n")


if __name__ == "__main__":
    main()
