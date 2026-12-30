# Movie Ticket Booking System using python programming language 

movies = {
    "Avatar": 200,
    "Avengers": 180,
    "Frozen": 150,
    "Spider-Man": 170
}

while True:
    print("\n===== MOVIE TICKET BOOKING =====")
    print("1. View Movies")
    print("2. Book Tickets")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Movies:")

        for movie, price in movies.items():
            print(movie, "- Rs.", price)

    elif choice == "2":
        movie = input("Enter movie name: ")

        if movie in movies:
            tickets = int(input("Enter number of tickets: "))

            if tickets > 0:
                total = movies[movie] * tickets

                print("\n===== BOOKING CONFIRMED =====")
                print("Movie:", movie)
                print("Tickets:", tickets)
                print("Total Amount: Rs.", total)
            else:
                print("Enter a valid ticket quantity!")
        else:
            print("Movie not available!")

    elif choice == "3":
        print("Thank you for using Movie Booking System!")
        break

    else:
        print("Invalid choice!")
      
