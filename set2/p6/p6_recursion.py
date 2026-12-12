# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# Activity: P6 - Recursion Toolkit
# Date: December 2026

# Base case: n is 0 or 1, return 1
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
 
 
# Base case: n is 0 return 0, n is 1 return 1
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)
 
 
# Base case: n is 0, return 0
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)
 
 
# Base case: the list is empty (False) or the first item is the target (True)
# Recursive call: search(items[1:], target)  -> checks the rest of the list
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)
 
 
def ask_number(prompt):
    """Ask for a whole number that is 0 or higher."""
    while True:
        try:
            n = int(input(prompt))
            if n >= 0:
                return n
            print("Please enter 0 or higher.")
        except ValueError:
            print("Please enter a whole number.")
 
 
def main():
    while True:
        print("\n=== RECURSION TOOLKIT ===")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of 1 to n")
        print("4. Search a list")
        print("5. Exit")
        choice = input("Choose (1-5): ")
 
        if choice == "1":
            n = ask_number("Enter n: ")
            print(str(n) + "! = " + str(factorial(n)))
        elif choice == "2":
            n = ask_number("How many terms? ")
            print("First " + str(n) + " terms:")
            for i in range(n):            # loop is outside the recursive function
                print(fibonacci(i), end=" ")
            print()
            print("Fibonacci(" + str(n) + ") = " + str(fibonacci(n)))
        elif choice == "3":
            n = ask_number("Enter n: ")
            print("Sum of 1 to " + str(n) + " = " + str(sum_numbers(n)))
        elif choice == "4":
            text = input("Enter numbers separated by spaces: ")
            items = text.split()
            target = input("Enter the number to find: ").strip()
            print("Found?", search(items, target))
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
 
 
main()
