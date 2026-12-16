
import os

FILENAME = "student_marks.txt"


def store_student(filename, name, marks):
    with open(filename, 'a') as file:
        file.write(f"{name},{marks}\n")

    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")


def display_and_calculate_average(filename):
    if not os.path.exists(filename):
        print("File does not exist!")
        return

    students = []
    total_marks = 0

    with open(filename, 'r') as file:
        for line in file:
            name, marks = line.strip().split(',')
            marks = int(marks)

            students.append((name, marks))
            total_marks += marks

    if len(students) == 0:
        print("No student records found.")
        return

    print("\n" + "-" * 45)
    print("             STUDENT MARKS LEDGER")
    print("-" * 45)

    print(f"{'No.':<5}{'Student Name':<20}{'Marks Obtained'}")
    print("-" * 45)

    for i, (name, marks) in enumerate(students, start=1):
        print(f"{i:<5}{name:<20}{marks}")

    print("-" * 45)

    total_students = len(students)
    average = total_marks / total_students

    print(f"Total Students : {total_students}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {average:.2f}")
    print("-" * 45)


# Pre-populate file with sample records if it does not exist
if not os.path.exists(FILENAME):
    with open(FILENAME, 'w') as file:
        file.write("Aman,85\n")
        file.write("Riya,92\n")
        file.write("Karan,78\n")


# Main menu
while True:
    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == '1':
        display_and_calculate_average(FILENAME)

    elif choice == '2':
        name = input("Enter Student Name: ")

        try:
            marks = int(input("Enter Marks (0-100): "))

            if 0 <= marks <= 100:
                store_student(FILENAME, name, marks)
            else:
                print("Invalid marks! Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter integer marks.")

    elif choice == '3':
        print("Thank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2, or 3.")
