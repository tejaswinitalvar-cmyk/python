# Personal Finance Manager using python programming language 

income = 0
expenses = {}

while True:
    print("\n===== PERSONAL FINANCE MANAGER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Expenses")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter income amount: "))

        if amount > 0:
            income += amount
            print("Income added successfully!")
        else:
            print("Enter a valid amount!")

    elif choice == "2":
        name = input("Enter expense name: ")
        amount = float(input("Enter expense amount: "))

        if amount > 0:
            expenses[name] = expenses.get(name, 0) + amount
            print("Expense added successfully!")
        else:
            print("Enter a valid amount!")

    elif choice == "3":
        print("\n===== EXPENSE REPORT =====")

        if expenses:
            for name, amount in expenses.items():
                print(name, ": Rs.", amount)
        else:
            print("No expenses recorded.")

    elif choice == "4":
        total_expenses = sum(expenses.values())
        balance = income - total_expenses

        print("\nTotal Income: Rs.", income)
        print("Total Expenses: Rs.", total_expenses)
        print("Remaining Balance: Rs.", balance)

    elif choice == "5":
        print("Thank you for using Finance Manager!")
        break

    else:
        print("Invalid choice!")
