# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# Activity: P7 - Student Management System with Classes
# Date: December 2026

class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title
 
    def display(self):
        return self.code + " - " + self.title
 
 
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = grade            # private attribute (double underscore)
 
    def get_grade(self):
        return self.__grade
 
    def set_grade(self, new_grade):
        # reject invalid values
        if new_grade < 0 or new_grade > 100:
            print("Invalid grade! Must be 0 to 100. Grade not changed.")
        else:
            self.__grade = new_grade
 
    def update_name(self, new_name):
        self.name = new_name
 
    def display_info(self):
        print("ID: " + self.student_id + " | Name: " + self.name
              + " | Grade: " + str(self.__grade))
 
 
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject          # a Section has a Subject
        self.students = []              # a Section holds many Students
 
    def add_student(self, student):
        self.students.append(student)
 
    def list_students(self):
        print("\nSection: " + self.section_name)
        print("Subject: " + self.subject.display())
        print("Students:")
        for student in self.students:
            student.display_info()
 
 
# ----- main program -----
subject = Subject("ELEC 4", "Python Programming")
section = Section("IV-BSIT-A", subject)
 
s1 = Student("2022-001", "Juan Dela Cruz", 88)
s2 = Student("2022-002", "Maria Santos", 92)
s3 = Student("2022-003", "Pedro Reyes", 79)
 
section.add_student(s1)
section.add_student(s2)
section.add_student(s3)
 
print("=== BEFORE UPDATE ===")
section.list_students()
 
print("\n=== UPDATING PEDRO REYES ===")
s3.update_name("Pedro M. Reyes")
s3.set_grade(85)        # valid
s3.set_grade(150)       # invalid, will be rejected
print("Pedro's grade is now:", s3.get_grade())
 
print("\n=== AFTER UPDATE ===")
section.list_students()
