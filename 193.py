# Student Record Management System using python programming language 

students = {}

while True:
    print("\n--- Student Record Management ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll = input("Enter roll number: ")
        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))

        students[roll] = {
            "name": name,
            "marks": marks
        }

        print("Student added successfully!")

    elif choice == "2":
        print("\n--- Student Records ---")

        if students:
            for roll, details in students.items():
                print("Roll Number:", roll)
                print("Name:", details["name"])
                print("Marks:", details["marks"])
                print("------------------")
        else:
            print("No student records found!")

    elif choice == "3":
        roll = input("Enter roll number to search: ")

        if roll in students:
            print("Name:", students[roll]["name"])
            print("Marks:", students[roll]["marks"])
        else:
            print("Student not found!")

    elif choice == "4":
        roll = input("Enter roll number to delete: ")

        if roll in students:
            del students[roll]
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    elif choice == "5":
        print("Thank you for using Student Record System!")
        break

    else:
        print("Invalid choice! Try again.")
      
