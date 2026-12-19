# Personal Digital Assistant using python programming language 

from datetime import datetime
import random

while True:
    print("\n===== PERSONAL DIGITAL ASSISTANT =====")
    print("1. Check Date and Time")
    print("2. Calculator")
    print("3. Generate Random Number")
    print("4. Motivational Quote")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        now = datetime.now()
        print("Date:", now.strftime("%d-%m-%Y"))
        print("Time:", now.strftime("%I:%M:%S %p"))

    elif choice == "2":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        print("Addition:", num1 + num2)
        print("Subtraction:", num1 - num2)
        print("Multiplication:", num1 * num2)

        if num2 != 0:
            print("Division:", num1 / num2)
        else:
            print("Cannot divide by zero!")

    elif choice == "3":
        number = random.randint(1, 100)
        print("Random Number:", number)

    elif choice == "4":
        quotes = [
            "Believe in yourself!",
            "Never stop learning!",
            "Dream big and work hard!",
            "Success comes from consistency!"
        ]
        print(random.choice(quotes))

    elif choice == "5":
        print("Thank you for using Personal Assistant!")
        break

    else:
        print("Invalid choice! Try again.")
      
