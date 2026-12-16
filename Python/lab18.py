
# Lab 18 - Mathematics Learning Tool

# 1. Factorial using Recursion
def factorial(n):

    if n <= 1:
        return 1

    else:
        return n * factorial(n - 1)


# 2. Fibonacci using Recursion
def fibonacci(n):

    if n == 0:
        return 0

    elif n == 1:
        return 1

    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# 3. Main Menu
while True:

    print("\nMATHEMATICS LEARNING TOOL")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    # Choice 1: Factorial
    if choice == "1":

        n = int(input("Enter a non-negative integer: "))

        if n < 0:
            print("Error! Please enter a non-negative number.")

        else:
            result = factorial(n)
            print("[RESULT] Factorial of", n, "is:", result)

    # Choice 2: Fibonacci Series
    elif choice == "2":

        terms = int(input("Enter number of terms to generate: "))

        if terms < 0:
            print("Error! Please enter a non-negative number.")

        else:
            series = []

            for i in range(terms):
                series.append(fibonacci(i))

            print("[RESULT] Fibonacci series (", terms, "terms):", series)

    # Choice 3: Exit
    elif choice == "3":

        print("Thank you for using the Mathematics Learning Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
