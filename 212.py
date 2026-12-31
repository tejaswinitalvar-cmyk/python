# Employee Salary Management System using python programming language 

employees = {}

while True:
    print("\n===== EMPLOYEE SALARY MANAGEMENT =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Calculate Salary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp_id = input("Enter employee ID: ")
        name = input("Enter employee name: ")
        basic_salary = float(input("Enter basic salary: "))

        employees[emp_id] = {
            "name": name,
            "salary": basic_salary
        }

        print("Employee added successfully!")

    elif choice == "2":
        if employees:
            for emp_id, details in employees.items():
                print("\nEmployee ID:", emp_id)
                print("Name:", details["name"])
                print("Basic Salary: Rs.", details["salary"])
        else:
            print("No employee records found.")

    elif choice == "3":
        emp_id = input("Enter employee ID to search: ")

        if emp_id in employees:
            print("Employee Name:", employees[emp_id]["name"])
            print("Basic Salary: Rs.", employees[emp_id]["salary"])
        else:
            print("Employee not found!")

    elif choice == "4":
        emp_id = input("Enter employee ID: ")

        if emp_id in employees:
            salary = employees[emp_id]["salary"]
            bonus = salary * 0.10
            total = salary + bonus

            print("Basic Salary: Rs.", salary)
            print("Bonus: Rs.", bonus)
            print("Total Salary: Rs.", total)
        else:
            print("Employee not found!")

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice!")
      
