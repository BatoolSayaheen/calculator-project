from operations import *

history = []

while True:
    print("\n=== Calculator Menu ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Show History")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "6":
        print("Good bye 👋")
        break

    if choice == "5":
        print("\n--- History ---")
        if len(history) == 0:
            print("No operations yet")
        else:
            for item in history:
                print(item)
        continue

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        result = add(num1, num2)
        print("Result =", result)
        history.append(f"{num1} + {num2} = {result}")

    elif choice == "2":
        result = subtract(num1, num2)
        print("Result =", result)
        history.append(f"{num1} - {num2} = {result}")

    elif choice == "3":
        result = multiply(num1, num2)
        print("Result =", result)
        history.append(f"{num1} * {num2} = {result}")

    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            result = divide(num1, num2)
            print("Result =", result)
            history.append(f"{num1} / {num2} = {result}")

    else:
        print("Invalid choice")