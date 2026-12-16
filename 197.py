# Restaurant Food Ordering System using python programming language 

menu = {
    "Pizza": 150,
    "Burger": 100,
    "Sandwich": 80,
    "Coffee": 50,
    "Juice": 60
}

total = 0

print("===== RESTAURANT MENU =====")

for item, price in menu.items():
    print(item, "- Rs.", price)

while True:
    choice = input("\nEnter food name (or 'done' to finish): ")

    if choice.lower() == "done":
        break

    if choice in menu:
        quantity = int(input("Enter quantity: "))
        if quantity > 0:
            cost = menu[choice] * quantity
            total += cost
            print("Added to order! Amount: Rs.", cost)
        else:
            print("Enter a valid quantity.")
    else:
        print("Item not available!")

print("\n===== FINAL BILL =====")
print("Total Amount: Rs.", total)
print("Thank you for ordering!")
