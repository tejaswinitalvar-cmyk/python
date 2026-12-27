# Student Attendance Management System using python programming language

attendance = {}

while True:
    print("\n===== ATTENDANCE MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. View Attendance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        attendance[name] = "Not Marked"
        print("Student added successfully!")

    elif choice == "2":
        name = input("Enter student name: ")

        if name in attendance:
            status = input("Enter P for Present or A for Absent: ")

            if status.upper() == "P":
                attendance[name] = "Present"
                print("Attendance marked as Present!")

            elif status.upper() == "A":
                attendance[name] = "Absent"
                print("Attendance marked as Absent!")

            else:
                print("Invalid attendance choice!")

        else:
            print("Student not found!")

    elif choice == "3":
        if attendance:
            print("\n===== ATTENDANCE REPORT =====")

            for name, status in attendance.items():
                print(name, "-", status)
        else:
            print("No student records found.")

    elif choice == "4":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice!")
