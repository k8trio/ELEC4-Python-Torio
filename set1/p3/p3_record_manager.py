# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# P3: Student Record Manager
# November 29, 2026

students = []        # list=keeps the names in the order they were added
lowercase_names = set()   # set=used to quickly check for duplicates
 
 
def add_student(name):
    name = name.strip()
    key = name.lower()                    # "Juan Cruz" and "juan cruz" matchcheckkkl
    if key in lowercase_names:
        print("'" + name + "' already exists. Not added.")
    else:
        students.append(name.title())
        lowercase_names.add(key)
        print("Added:", name.title())
 
 
def remove_student(name):
    key = name.strip().lower()
    if key not in lowercase_names:
        print("Student not found.")
        return
    for student in students:
        if student.lower() == key:
            students.remove(student)
            break
    lowercase_names.remove(key)
    print("Removed:", name.strip().title())
 
 
def search_student(keyword):
    keyword = keyword.strip().lower()
    found = False
    for student in students:
        if keyword in student.lower():    # partial match
            print("Found:", student)
            found = True
    if not found:
        print("No student matches '" + keyword + "'.")
 
 
def display_students():
    if len(students) == 0:
        print("No students yet.")
        return
    print("\n--- STUDENT LIST (A-Z) ---")
    number = 1
    for student in sorted(students):
        print(str(number) + ". " + student)
        number += 1
    print("Total students:", len(students))
 
 
def main():
    while True:
        print("\n=== STUDENT RECORD MANAGER ===")
        print("1. Add student")
        print("2. Remove student")
        print("3. Search student")
        print("4. Display all students")
        print("5. Exit")
        choice = input("Choose (1-5): ")
 
        if choice == "1":
            add_student(input("Enter name: "))
        elif choice == "2":
            remove_student(input("Enter name to remove: "))
        elif choice == "3":
            search_student(input("Enter name or part of name: "))
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
 
 
main()
 
