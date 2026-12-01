# Age Calculator using python programming language

from datetime import date, datetime

print("Welcome to Age Calculator!")

dob_input = input("Enter your date of birth (DD-MM-YYYY): ")

try:
    dob = datetime.strptime(dob_input, "%d-%m-%Y").date()
    today = date.today()

    if dob > today:
        print("Invalid date! Date of birth cannot be in the future.")

    else:
        age = today.year - dob.year

        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1

        total_days = (today - dob).days

        print("\n--- Age Report ---")
        print("Date of Birth:", dob.strftime("%d-%m-%Y"))
        print("Your Age:", age, "years")
        print("Total Days Lived:", total_days, "days")

except ValueError:
    print("Invalid date format! Please use DD-MM-YYYY.")
