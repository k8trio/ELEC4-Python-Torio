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
 

 
def main():
    while True:
        print("\n=== SAFE MENU PROGRAM ===")
        print("1. Divide two numbers")
        print("2. Exit")
        choice = input("Choose (1-2): ")
 
        if choice == "1":
            divide_numbers()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please type 1 or 2.")
 
 
main()
