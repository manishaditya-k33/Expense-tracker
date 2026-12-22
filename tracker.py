expenses = []  # each item is [name, amount]

while True:
    print("\n1. Add expense")
    print("2. Show expenses")
    print("3. Show total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Expense name: ")
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Please enter a number")
            continue
        expenses.append([name, amount])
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

    else:
        print("Invalid choice")
