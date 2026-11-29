# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# P2: Custom Module: student_utils 
# November 29, 2026

import student_utils                      # style 1 = import the whole module
from student_utils import get_status      # style 2 = import one name only
from datetime import datetime             # built-in module
 
 
def main():
    name = input("Student name: ")
    grades = []
    count = int(input("How many grades? "))
    for i in range(count):
        grades.append(float(input("Grade " + str(i + 1) + ": ")))
 
    average = student_utils.calculate_average(grades)   # module.function()
    highest = student_utils.get_highest(grades)
    lowest = student_utils.get_lowest(grades)
    status = get_status(average)                         #direct call since ni-import natin specifically itong func 
 
    print("\n===== GRADE REPORT =====")
    print("Student :", name)
    print("Average :", round(average, 2))
    print("Highest :", highest)
    print("Lowest  :", lowest)
    print("Status  :", status)
    print("Generated on:", datetime.now().strftime("%B %d, %Y %I:%M %p"))
 
 
main()
