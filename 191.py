# Currency Converter using python programming language

import requests

print("Welcome to Currency Converter!")

base = input("Enter base currency (e.g. USD): ").upper()
target = input("Enter target currency (e.g. INR): ").upper()
amount = float(input("Enter amount: "))

url = f"https://open.er-api.com/v6/latest/{base}"

try:
    response = requests.get(url, timeout=10)
    data = response.json()

    if response.status_code == 200 and data.get("result") == "success":
        rates = data["rates"]

        if target in rates and amount >= 0:
            converted = amount * rates[target]

            print("\n--- Conversion Result ---")
            print("Original Amount:", amount, base)
            print("Converted Amount:", round(converted, 2), target)
        else:
            print("Invalid currency or amount!")

    else:
        print("Unable to fetch exchange rates!")

except requests.exceptions.RequestException:
    print("Internet connection error!")

except ValueError:
    print("Please enter a valid amount!")
