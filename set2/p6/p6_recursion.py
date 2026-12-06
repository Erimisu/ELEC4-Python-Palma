# Name: ERICKA JOY C. PALMA
# Section: IV-BSIT-B
# Activity: P6: Recursion Toolkit
# Date: December 2026

# Base case: when n reaches 0, return 1
# Recursive call: Multiply n by factorial(n - 1)
def factorial(n):

    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

# First Base case: return 0 when n is 0, and 1 when n is 1
# Recursive call: add fibonacci(n-1) + fibonacci(n-2)
def fibonacci(n):

    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Base case: when n reaches 0, return 0.
# Recursive call: Add n to sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)  

# Base case: Return False if the list is empty.
# Recursive call: Search the remaining items in the list.
def search(items, target):
    if len(items) == 0:
        return False
    elif items[0] == target:
        return True
    else:
        return search(items[1:], target)

# Main program
while True:
    print("\n================================\n   RECURSION TOOLKIT   \n================================\n")

    print("[1] Factorial")
    print("[2] Fibonacci")
    print("[3] Sum of Numbers")
    print("[4] Search in List")
    print("[5] Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        try:
            number = int(input("\nEnter a number: "))

            if number < 0:
                print("Please enter a non-negative number.")
            else:
                print("Factorial:", factorial(number))

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    elif choice == "2":
        try:
            number = int(input("\nEnter the number of terms: "))

            if number <= 0:
                print("Please enter a positive number.")
            else:
                print("The", number, "th Fibonacci number:",
                      fibonacci(number - 1))

                print("First", number, "terms:")
                for i in range(number):
                    print(fibonacci(i), end=" ") # keep the numbers on the same line
                print()

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    elif choice == "3":
        try:
            number = int(input("\nEnter a number: "))

            if number < 0:
                print("Please enter a non-negative number.")
            else:
                print("Sum:", sum_numbers(number))

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    elif choice == "4":
        try:
            items = input("\nEnter numbers separated by spaces: ").split()
            items = [int(item) for item in items]

            target = int(input("Enter the number to search: "))

            if search(items, target):
                print("Target found in the list!")
            else:
                print("Target not found in the list.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")

    elif choice == "5":
        print("\nThank you for using the Recursion Toolkit!")
        break

    else:
        print("Invalid choice! Please try again.")






#01 def factorial(n) = the factorial function that accept one parameter.
#02 def fibonacci(n) = this function adds the first two numbers to calculate the next number.
#03 def sum_numbers(n) = this function calculates the sum of all numbers starting from 1 up to the number entered by the user.
#04 def search(items, target) = this function searches for a specific value inside a list.

# Factorial: multiplying a positive number by all the positive numbers below it.

    # 5! = 5 x 4 x 3 x 2 x 1
    # 5 x 4 = [20] x 3 = [60] x 2 = [120] x 1 = [120]


# Fibonacci: is a series of numbers. Adds the first two numbers to calculate the next number. it starts counting at zero (0)

    # series of number: 0, 1, 1, 2, 3, 5, 8, 13
    # 0 + 1 = 1
    # 1 + 1 = 2
    # 1 + 2 = 3

# Sum of Numbers: calculates the sum of all numbers starting from 1 up to the number entered by the user.

    # for example, 5
    # 1 + 2 + 3 + 4 + 5 = 15

# Search in List: searches for a specific value inside a list.

    # items = [10, 20, 30, 40, 50]
    # target = 30

# Main program: keep the menu running until user pinili ang [5]Exit

    # try-except to prevent the program from crashing pag invalid ang input