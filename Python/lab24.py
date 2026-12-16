
import csv
import os

FILENAME = "students_data.csv"


# Create sample CSV file if it does not exist
def create_sample_file(filename):
    if not os.path.exists(filename):
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)

            writer.writerow(["RollNo", "Name", "Subject", "Marks"])

            writer.writerows([
                [101, "Aman", "Python", 85],
                [102, "Riya", "Python", 92],
                [103, "Karan", "Python", 45],
                [104, "Neha", "Python", 78],
                [105, "Rohit", "Python", 38],
                [106, "Pooja", "Python", 62]
            ])


# Function to read and display all students
def read_all_students(filename):
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)

        print("\n" + "=" * 55)
        print("              ALL ENROLLED STUDENTS")
        print("=" * 55)

        print(f"{'Roll No':<12}{'Name':<12}{'Subject':<15}{'Marks'}")
        print("-" * 45)

        count = 0

        for row in reader:
            print(
                f"{row['RollNo']:<12}"
                f"{row['Name']:<12}"
                f"{row['Subject']:<15}"
                f"{row['Marks']}"
            )
            count += 1

        print("-" * 45)
        print(f"Total Records: {count}")


# Function to filter students scoring above threshold
def filter_students_above_threshold(filename, threshold=50):
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)

        print("\n" + "=" * 55)
        print(f"          STUDENTS WITH MARKS > {threshold}")
        print("=" * 55)

        print(f"{'Roll No':<12}{'Name':<12}{'Subject':<15}{'Marks'}")
        print("-" * 45)

        count = 0

        for row in reader:
            if int(row['Marks']) > threshold:
                print(
                    f"{row['RollNo']:<12}"
                    f"{row['Name']:<12}"
                    f"{row['Subject']:<15}"
                    f"{row['Marks']}"
                )
                count += 1

        print("-" * 45)
        print(f"Qualified Students Count: {count}")


# Main program
create_sample_file(FILENAME)

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == '1':
        read_all_students(FILENAME)

    elif choice == '2':
        filter_students_above_threshold(FILENAME, 50)

    elif choice == '3':
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
