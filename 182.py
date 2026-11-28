# Loan EMI Calculator using python programming language

print("Welcome to Loan EMI Calculator!")

principal = float(input("Enter loan amount (Rs.): "))
annual_rate = float(input("Enter annual interest rate (%): "))
months = int(input("Enter loan duration in months: "))

if principal <= 0 or annual_rate < 0 or months <= 0:
    print("Please enter valid loan details!")

else:
    monthly_rate = annual_rate / (12 * 100)

    if monthly_rate == 0:
        emi = principal / months
    else:
        emi = (
            principal * monthly_rate *
            (1 + monthly_rate) ** months
        ) / (
            (1 + monthly_rate) ** months - 1
        )

    total_payment = emi * months
    total_interest = total_payment - principal

    print("\n--- Loan EMI Report ---")
    print("Loan Amount: Rs.", round(principal, 2))
    print("Monthly EMI: Rs.", round(emi, 2))
    print("Total Payment: Rs.", round(total_payment, 2))
    print("Total Interest: Rs.", round(total_interest, 2))
