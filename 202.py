# Student Information Management System using python programming language 

students = {}

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll = input("Enter roll number: ")
        name = input("Enter student name: ")
        age = input("Enter age: ")

        students[roll] = {
            "name": name,
            "age": age
        }

        print("Student added successfully!")

    elif choice == "2":
        if students:
            for roll, details in students.items():
                print("\nRoll Number:", roll)
                print("Name:", details["name"])
                print("Age:", details["age"])
        else:
            print("No student records found.")

    elif choice == "3":
        roll = input("Enter roll number to search: ")

        if roll in students:
            print("Name:", students[roll]["name"])
            print("Age:", students[roll]["age"])
        else:
            print("Student not found!")

    elif choice == "4":
        roll = input("Enter roll number to update: ")

        if roll in students:
            students[roll]["name"] = input("Enter new name: ")
            students[roll]["age"] = input("Enter new age: ")
            print("Student updated successfully!")
        else:
            print("Student not found!")

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice!")
      
