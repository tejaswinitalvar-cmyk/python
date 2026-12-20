# Smart To-Do List using python programming language 

file_name = "tasks.txt"

while True:
    print("\n===== SMART TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete All Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")

        with open(file_name, "a") as file:
            file.write(task + "\n")

        print("Task added successfully!")

    elif choice == "2":
        try:
            with open(file_name, "r") as file:
                tasks = file.readlines()

            print("\nYour Tasks:")

            if tasks:
                for i, task in enumerate(tasks, start=1):
                    print(i, ".", task.strip())
            else:
                print("No tasks available.")

        except FileNotFoundError:
            print("No tasks available.")

    elif choice == "3":
        confirm = input("Delete all tasks? (yes/no): ")

        if confirm.lower() == "yes":
            with open(file_name, "w") as file:
                pass

            print("All tasks deleted!")

    elif choice == "4":
        print("Thank you! Keep completing your tasks.")
        break

    else:
        print("Invalid choice!")
      
