# Simple Billing System using python programming language 

items = []

print("===== BILLING SYSTEM =====")

while True:
    name = input("\nEnter item name (or 'done' to finish): ")

    if name.lower() == "done":
        break

    price = float(input("Enter item price: "))
    quantity = int(input("Enter quantity: "))

    total = price * quantity

    items.append([name, price, quantity, total])

# Display bill
print("\n========== FINAL BILL ==========")

grand_total = 0

for item in items:
    print(item[0], "-", item[1], "x", item[2], "=", item[3])
    grand_total += item[3]

print("--------------------------------")
print("Grand Total: Rs.", grand_total)
print("Thank you for shopping!")
