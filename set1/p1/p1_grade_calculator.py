# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# P1: Student Grade Calculator
# November 29, 2026
 
PASSING_AVERAGE = 75 
 
def enter_grades():
    """Ask for grades one by one and return them as a list."""
    grades = []
    print("Type a grade from 0 to 100. Type 'done' when finished.")
    while True:
        text = input("Grade #" + str(len(grades) + 1) + ": ")
        if text.lower() == "done":
            break
        try:
            grade = float(text)
        except ValueError:
            print("Invalid input. Please type a number.")
            continue
        if grade < 0 or grade > 100:
            print("Grade must be from 0 to 100.")
        else:
            grades.append(grade)
    return grades
 
 
def compute_average(grades):
    """Return the average of the grades list."""
    return sum(grades) / len(grades)
 
 
def get_highest(grades):
    """Return the highest grade."""
    return max(grades)
 
 
def get_lowest(grades):
    """Return the lowest grade."""
    return min(grades)
 
 
def get_status(average):
    """Return PASSED or FAILED based on the passing average."""
    if average >= PASSING_AVERAGE:
        return "PASSED"
    return "FAILED"
 
 
def show_results(student_name, grades):
    """Print the results. Printing is done here, not in the computing functions."""
    average = compute_average(grades)      # 'average' is a local variable
    print("\n--- RESULTS FOR " + student_name.upper() + " ---")
    print("Grades  :", grades)
    print("Average : " + str(round(average, 2)))
    print("Highest :", get_highest(grades))
    print("Lowest  :", get_lowest(grades))
    print("Status  :", get_status(average))
 
 
def main():
    student_name = ""
    grades = []
    while True:
        print("\n=== STUDENT GRADE CALCULATOR ===")
        print("1. Enter grades")
        print("2. View results")
        print("3. Exit")
        choice = input("Choose (1-3): ")
 
        if choice == "1":
            student_name = input("Student name: ")
            grades = enter_grades()
        elif choice == "2":
            if len(grades) == 0:
                print("No grades yet. Choose option 1 first.")
            else:
                show_results(student_name, grades)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1, 2, or 3.")
 
 
main()
 
