# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# P4: Safe Menu Program Student Record Manager
# November 29, 2026

def divide_numbers():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        result = a / b
    except ValueError:
        print("Error: please enter numbers only.")
    except ZeroDivisionError:
        print("Error: you cannot divide by zero.")
    else:
        # runs only when no error happened
        print(str(a) + " / " + str(b) + " = " + str(result))
    finally:
        # always runs
        print("Division attempt finished.")
 
 
def open_file():
    file_name = input("Enter file name: ")
    try:
        with open(file_name, "r") as file:
            contents = file.read()
    except FileNotFoundError:
        print("Error: the file '" + file_name + "' was not found.")
    else:
        print("\n--- FILE CONTENTS ---")
        print(contents)
    finally:
        print("File operation finished.")
 
 
def main():
    while True:
        print("\n=== SAFE MENU PROGRAM ===")
        print("1. Divide two numbers")
        print("2. Open a file")
        print("3. Exit")
        choice = input("Choose (1-3): ")
 
        if choice == "1":
            divide_numbers()
        elif choice == "2":
            open_file()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please type 1, 2, or 3.")
 
 
main()
