
# Lab 19 - Student Notes Management System

import os

# 1. Write Notes Function
def write_notes(filename, content):

    with open(filename, "w") as file:
        file.write(content)

    print("[SUCCESS] Notes successfully saved to", filename)


# 2. Read Notes Function
def read_notes(filename):

    if os.path.exists(filename):

        with open(filename, "r") as file:
            content = file.read()

        print("\n--- Notes Content (notes.txt) ---")
        print(content)

    else:
        print("No notes file exists yet.")


# 3. Main Menu
while True:

    print("\nSTUDENT NOTES MANAGEMENT SYSTEM")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    # Choice 1: Write Notes
    if choice == "1":

        notes = input("Enter notes to save: ")

        write_notes("notes.txt", notes)

    # Choice 2: View Notes
    elif choice == "2":

        read_notes("notes.txt")

    # Choice 3: Exit
    elif choice == "3":

        print("Thank you for using the Notes Management System. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
