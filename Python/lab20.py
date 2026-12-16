
# Lab 20 - Daily Log Book

# 1. Pre-populate the file with sample entries
filename = "daily_log.txt"

with open(filename, "w") as file:
    file.write("[01] 09:00 AM - System server startup verified.\n")
    file.write("[02] 10:30 AM - Morning attendance synchronized.\n")
    file.write("[03] 02:15 PM - Network security patch applied.\n")


# 2. Append Entry Function
def append_entry(filename, entry):

    with open(filename, "a") as file:
        file.write(entry + "\n")

    print("[SUCCESS] New entry logged to", filename)


# 3. Display Log Function
def display_log(filename):

    with open(filename, "r") as file:
        content = file.readlines()

    print("\n-------- DAILY LOG BOOK --------")

    for line in content:
        print(line.strip())

    print("\nTotal Logged Entries:", len(content))


# 4. Main Menu
while True:

    print("\nOFFICE DAILY LOG BOOK")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    # Choice 1: Add Log Entry
    if choice == "1":

        entry = input("Enter log entry: ")

        append_entry(filename, entry)

    # Choice 2: Display Complete Log
    elif choice == "2":

        display_log(filename)

    # Choice 3: Exit
    elif choice == "3":

        print("Thank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1-3.")
