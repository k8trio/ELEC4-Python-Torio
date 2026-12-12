# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 2026
 
 
class Person:                       # parent class
    def __init__(self, name, age):
        self.name = name
        self.age = age
 
    def introduce(self):
        print("Hi, I am " + self.name + " and I am " + str(self.age) + " years old.")
 
 
class Student(Person):              # child class
    def __init__(self, name, age, course):
        super().__init__(name, age)     # reuse the parent's __init__
        self.course = course
 
    def introduce(self):                # method overriding
        print("Hello! I'm " + self.name + ", a " + self.course + " student.")
 
 
class Teacher(Person):              # child class
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject
 
    def introduce(self):                # method overriding
        print("Good day. I am " + self.name + ". I teach " + self.subject + ".")
 
 
# polymorphism: different objects in one list, same method call
people = [
    Person("Ana Lopez", 40),
    Student("Juan Dela Cruz", 21, "BSIT"),
    Student("Maria Santos", 20, "BSIT"),
    Teacher("Sir Carl", 30, "Python Programming"),
]
 
for person in people:
    person.introduce()      # each object uses its own version
 