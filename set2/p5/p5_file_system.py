# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: December 2026
 
import os
 
# students.txt is saved in the same folder as this program
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.txt")
# one student per line:  id|full name|course/section|average
 
 
def load_students():
    """Read students.txt and return a list of dictionaries."""
    students = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                students.append({
                    "id": parts[0],
                    "name": parts[1],
                    "course": parts[2],
                    "average": float(parts[3]),
                })
    except FileNotFoundError:
        print("students.txt not found yet. Starting with an empty list.")
    return students
 
 
def save_all(students):
    """Rewrite the whole file (used after an update)."""
    with open(FILE_NAME, "w") as file:
        for s in students:
            file.write(s["id"] + "|" + s["name"] + "|" + s["course"] + "|"
                       + str(s["average"]) + "\n")
 
 
def add_student(students):
    student_id = input("Student ID: ").strip()
    for s in students:
        if s["id"] == student_id:
            print("That ID already exists.")
            return
    name = input("Full name: ").strip()
    course = input("Course/Section: ").strip()
    try:
        average = float(input("General average: "))
    except ValueError:
        print("Error: the average must be a number. Student not added.")
        return
    new_student = {"id": student_id, "name": name,
                   "course": course, "average": average}
    students.append(new_student)
    # append mode adds one new line at the end of the file
    with open(FILE_NAME, "a") as file:
        file.write(student_id + "|" + name + "|" + course + "|"
                   + str(average) + "\n")
    print("Student saved.")
 
 
def display_all(students):
    if len(students) == 0:
        print("No records yet.")
        return
    print("\nID        NAME                  COURSE/SECTION   AVERAGE")
    for s in students:
        print(s["id"].ljust(10) + s["name"].ljust(22)
              + s["course"].ljust(17) + str(s["average"]))
 
 
def search_by_id(students):
    student_id = input("Enter ID to search: ").strip()
    for s in students:
        if s["id"] == student_id:
            print("Found:", s["name"], "|", s["course"], "|", s["average"])
            return
    print("No student with that ID.")
 
 
def update_student(students):
    student_id = input("Enter ID to update: ").strip()
    for s in students:
        if s["id"] == student_id:
            print("Leave blank to keep the old value.")
            new_name = input("New name (" + s["name"] + "): ").strip()
            new_course = input("New course/section (" + s["course"] + "): ").strip()
            new_avg = input("New average (" + str(s["average"]) + "): ").strip()
            if new_name != "":
                s["name"] = new_name
            if new_course != "":
                s["course"] = new_course
            if new_avg != "":
                try:
                    s["average"] = float(new_avg)
                except ValueError:
                    print("Invalid average. Old average kept.")
            save_all(students)
            print("Record updated and saved.")
            return
    print("No student with that ID.")
 
 
def main():
    students = load_students()
    while True:
        print("\n=== STUDENT INFORMATION SYSTEM ===")
        print("1. Add student")
        print("2. Display all")
        print("3. Search by ID")
        print("4. Update student")
        print("5. Exit")
        choice = input("Choose (1-5): ")
 
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all(students)
        elif choice == "3":
            search_by_id(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
 
 
main()
