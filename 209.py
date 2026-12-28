# Online Shopping Cart System using python programming language 

products = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Headphones": 1500,
    "Mouse": 500,
    "Keyboard": 1000
}

cart = {}

while True:
    print("\n===== ONLINE SHOPPING CART =====")
    print("1. View Products")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Remove Item")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Products:")
        for name, price in products.items():
            print(name, "- Rs.", price)

    elif choice == "2":
        name = input("Enter product name: ")

        if name in products:
            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                cart[name] = cart.get(name, 0) + quantity
                print("Product added to cart!")
            else:
                print("Enter a valid quantity!")
        else:
            print("Product not available!")

    elif choice == "3":
        if cart:
            total = 0
            print("\n===== YOUR CART =====")

            for name, quantity in cart.items():
                cost = products[name] * quantity
                print(name, "x", quantity, "=", cost)
                total += cost

            print("Total Amount: Rs.", total)
        else:
            print("Your cart is empty!")

    elif choice == "4":
        name = input("Enter product name to remove: ")

        if name in cart:
            del cart[name]
            print("Product removed successfully!")
        else:
            print("Product not found in cart!")

    elif choice == "5":
        total = sum(products[name] * quantity
                    for name, quantity in cart.items())

        print("Final Bill: Rs.", total)
        print("Thank you for shopping!")
        break

    elif choice == "6":
        print("Thank you! Visit again.")
        break

    else:
        print("Invalid choice!")
      
