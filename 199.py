# Personal Expense Analyzer using python programming language 

expenses = {}

while True:
    name = input("\nEnter expense name (or 'done' to finish): ")

    if name.lower() == "done":
        break

    amount = float(input("Enter expense amount: "))

    if amount > 0:
        expenses[name] = expenses.get(name, 0) + amount
        print("Expense added successfully!")
    else:
        print("Enter a valid amount!")

print("\n===== EXPENSE REPORT =====")

if expenses:
    total = sum(expenses.values())

    for name, amount in expenses.items():
        print(name, ": Rs.", amount)

    print("-------------------------")
    print("Total Expenses: Rs.", total)
    print("Highest Expense:", max(expenses, key=expenses.get))
else:
    print("No expenses recorded.")
  
