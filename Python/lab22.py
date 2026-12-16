
# Lab 22 - Keyword Search Utility

# 1. Create Sample Document
filename = "report.txt"

with open(filename, "w") as file:
    file.write("Annual Technology and AI Progress Report.\n")
    file.write("The adoption of Artificial Intelligence accelerated across business units.\n")
    file.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
    file.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
    file.write("The company plans further investments in AI research and machine learning.\n")


# 2. Search Keyword Function
def search_keyword(filename, keyword):

    count = 0

    with open(filename, "r") as file:

        for line_number, line in enumerate(file, start=1):

            if keyword.lower() in line.lower():

                count = count + line.lower().count(keyword.lower())

                print("Line", line_number, ":", line.strip())

    print("\n[FOUND] Total occurrences of", keyword, ":", count)


# 3. Display Document Function
def display_document(filename):

    with open(filename, "r") as file:

        lines = file.readlines()

    print("\n--- Full Report Document (report.txt) ---")

    for i, line in enumerate(lines, start=1):
        print(i, "|", line.strip())


# 4. Main Menu
while True:

    print("\nKEYWORD SEARCH UTILITY")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    # Choice 1: Search Keyword
    if choice == "1":

        keyword = input("Enter keyword to search: ")

        search_keyword(filename, keyword)

    # Choice 2: View Document
    elif choice == "2":

        display_document(filename)

    # Choice 3: Exit
    elif choice == "3":

        print("Thank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1-3.")
