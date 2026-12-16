
# Lab 21 - Document Statistics Tool

import os

# 1. Create Sample Document
filename = "document.txt"

with open(filename, "w") as file:
    file.write("Artificial Intelligence is transforming modern industries.\n")
    file.write("Python provides powerful libraries for text processing and data analysis.\n")
    file.write("Developers use file handling to store and retrieve persistent records.\n")
    file.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")


# 2. Calculate Document Statistics
def get_document_statistics(filename):

    with open(filename, "r") as file:
        content = file.read()

    line_count = len(content.splitlines())
    word_count = len(content.split())
    char_count = len(content)

    return line_count, word_count, char_count


# 3. Display Document
def display_document(filename):

    with open(filename, "r") as file:

        lines = file.readlines()

    print("\n--- Document Preview (document.txt) ---")

    for i, line in enumerate(lines, start=1):
        print(i, "|", line.strip())


# 4. Main Menu
while True:

    print("\nDOCUMENT STATISTICS ANALYZER")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    # Choice 1: Document Statistics
    if choice == "1":

        if os.path.exists(filename):

            line_count, word_count, char_count = get_document_statistics(filename)

            print("\n-------- DOCUMENT REPORT --------")
            print("Target File    :", filename)
            print("Total Lines    :", line_count)
            print("Total Words    :", word_count)
            print("Total Characters:", char_count)

        else:
            print("Document does not exist.")

    # Choice 2: Display Document
    elif choice == "2":

        if os.path.exists(filename):
            display_document(filename)
        else:
            print("Document does not exist.")

    # Choice 3: Exit
    elif choice == "3":

        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1-3.")
