from operations import *

history = []

def save_to_file(text):
    with open("history.txt", "a") as f:
        f.write(text + "\n")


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
        try:
            with open("history.txt", "r") as f:
                print(f.read())
        except:
            print("No history yet")
        continue

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        result = add(num1, num2)
        print("Result =", result)

        record = f"{num1} + {num2} = {result}"
        history.append(record)
        save_to_file(record)

    elif choice == "2":
        result = subtract(num1, num2)
        print("Result =", result)

        record = f"{num1} - {num2} = {result}"
        history.append(record)
        save_to_file(record)

    elif choice == "3":
        result = multiply(num1, num2)
        print("Result =", result)

        record = f"{num1} * {num2} = {result}"
        history.append(record)
        save_to_file(record)

    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            result = divide(num1, num2)
            print("Result =", result)

            record = f"{num1} / {num2} = {result}"
            history.append(record)
            save_to_file(record)

    else:
        print("Invalid choice")