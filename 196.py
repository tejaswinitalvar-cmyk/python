# Bank Account Management System using python programming language 

balance = 0

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print("Money deposited successfully!")
        else:
            print("Enter a valid amount.")

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount <= balance:
            balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance!")

    elif choice == "3":
        print("Current Balance: Rs.", balance)

    elif choice == "4":
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice!")
      
