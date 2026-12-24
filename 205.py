# Personal Password Manager using python programming language 

passwords = {}

while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        website = input("Enter website name: ")
        username = input("Enter username: ")
        password = input("Enter password: ")

        passwords[website] = [username, password]

        print("Password saved successfully!")

    elif choice == "2":
        if passwords:
            for website, details in passwords.items():
                print("\nWebsite:", website)
                print("Username:", details[0])
                print("Password:", details[1])
        else:
            print("No passwords saved.")

    elif choice == "3":
        website = input("Enter website name to search: ")

        if website in passwords:
            print("Username:", passwords[website][0])
            print("Password:", passwords[website][1])
        else:
            print("Website not found!")

    elif choice == "4":
        print("Thank you for using Password Manager!")
        break

    else:
        print("Invalid choice!")
      
