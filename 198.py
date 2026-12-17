# Student Grade Management System using python programming language 

students = {}

while True:
    name = input("\nEnter student name (or 'done' to finish): ")

    if name.lower() == "done":
        break

    marks = []

    for i in range(3):
        mark = float(input(f"Enter subject {i + 1} marks: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 35:
        grade = "D"
    else:
        grade = "Fail"

    students[name] = [total, average, grade]

print("\n===== STUDENT RESULTS =====")

for name, result in students.items():
    print("\nName:", name)
    print("Total Marks:", result[0])
    print("Average:", round(result[1], 2))
    print("Grade:", result[2])
  
