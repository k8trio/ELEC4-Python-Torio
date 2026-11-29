# TORIO, NATHALIE KATE LALUAN
# IV-BSIT-B
# P2: Custom Module: student_utils 
# November 29, 2026

PASSING_AVERAGE = 75
 
 
def calculate_average(grades):
    """Return the average of a list of grades."""
    return sum(grades) / len(grades)
 
 
def get_status(average):
    """Return PASSED or FAILED."""
    if average >= PASSING_AVERAGE:
        return "PASSED"
    return "FAILED"
 
 
def get_highest(grades):
    """Return the highest grade."""
    return max(grades)
 
 
def get_lowest(grades):
    """Return the lowest grade."""
    return min(grades)
 
 
# This runs only when you run student_utils.py directly,
# not when another file imports it.
if __name__ == "__main__":
    test = [80, 90, 70]
    print("Testing module:", calculate_average(test))
