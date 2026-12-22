import json
import os

expenses = []
if os.path.exists("expenses.json"):
    with open("expenses.json") as f:
        expenses = json.load(f)  # each item is [name, amount]

while True:
    print("\n1. Add expense")
    print("2. Show expenses")
    print("3. Show total")
    print("4. Exit")
    print("5. Delete")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Expense name: ")
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Please enter a number")
            continue
        expenses.append([name, amount])
        with open("expenses.json", "w") as f:
            json.dump(expenses, f)
        print("Added")

    elif choice == "2":
        if not expenses:
            print("No expenses yet")
        for name, amount in expenses:
            print(name, "-", amount)

    elif choice == "3":
        total = 0
        for name, amount in expenses:
            total = total + amount
        print("Total:", total)

    elif choice == "4":
        print("Bye!")
        break
    elif choice == "5":
        if not expenses:
            print("No expenses to delete")
            continue

        for i, (name, amount) in enumerate(expenses, start=1):
            print(i, name, "-", amount)

        number = input("Which number to delete? ")

        if number.isdigit() and 1 <= int(number) <= len(expenses):
            expenses.pop(int(number) - 1)
            with open("expenses.json", "w") as f:
                json.dump(expenses, f)
            print("Deleted")
        else:
            print("Invalid number")
    else:
        print("Invalid choice")
