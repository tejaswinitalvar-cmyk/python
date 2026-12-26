# Daily Habit Tracker using python programming language

habits = {}

while True:
    print("\n===== DAILY HABIT TRACKER =====")
    print("1. Add Habit")
    print("2. View Habits")
    print("3. Mark Habit as Completed")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        habit = input("Enter habit name: ")

        habits[habit] = "Not Completed"
        print("Habit added successfully!")

    elif choice == "2":
        if habits:
            print("\nYour Habits:")

            for habit, status in habits.items():
                print(habit, "-", status)
        else:
            print("No habits added.")

    elif choice == "3":
        habit = input("Enter habit name: ")

        if habit in habits:
            habits[habit] = "Completed"
            print("Habit marked as completed!")
        else:
            print("Habit not found!")

    elif choice == "4":
        print("Keep building good habits!")
        break

    else:
        print("Invalid choice!")
