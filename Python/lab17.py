
# Lab 17 - Student Records Handling

# 1. Data Setup
students = {
    "101": {"Name": "Aman", "Marks": [85, 90, 78]},
    "102": {"Name": "Riya", "Marks": [92, 88, 95]},
    "103": {"Name": "Karan", "Marks": [74, 80, 82]}
}


# 2. Calculate Total and Average
def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average


# 3. Display Student
def display_student(roll, student):
    total, average = calculate_results(student["Marks"])

    print("Roll No:", roll,
          "| Name:", student["Name"],
          "| Marks:", student["Marks"],
          "| Total:", total,
          "| Average:", round(average, 2))


# 4. Add New Student
def add_student(records, roll, name, marks):

    if roll in records:
        print("Error! Roll Number already exists.")
    else:
        records[roll] = {
            "Name": name,
            "Marks": marks
        }
        print("Student", name, "added successfully!")


# 5. Main Menu
while True:

    print("\nSTUDENT RECORDS MANAGEMENT SYSTEM")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice (1-4): ")

    # Choice 1: Display All Students
    if choice == "1":

        print("\n--- All Student Records ---")

        for roll, student in students.items():
            display_student(roll, student)

        print("Total Students:", len(students))

    # Choice 2: Add New Student
    elif choice == "2":

        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")

        marks = []

        for i in range(3):
            mark = int(input("Enter marks: "))
            marks.append(mark)

        add_student(students, roll, name, marks)

    # Choice 3: Search Student
    elif choice == "3":

        roll = input("Enter Roll Number to search: ")

        student = students.get(roll)

        if student:
            print("\nRECORD FOUND")
            display_student(roll, student)
        else:
            print("ERROR! No student found with Roll Number", roll)

    # Choice 4: Exit
    elif choice == "4":

        print("Thank you for using Student Records System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-4.")
