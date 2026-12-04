
# Named constants
ASSIGNMENT_MAX = 30
MIDTERM_MAX = 30
FINAL_MAX = 40
MIN_GRADE = 0

# Input
assignment = float(input("Enter assignment grade (0-30): "))
midterm = float(input("Enter midterm grade (0-30): "))
final_exam = float(input("Enter final exam grade (0-40): "))

# Validate each grade
valid = True

if assignment < MIN_GRADE or assignment > ASSIGNMENT_MAX:
    print("Invalid assignment grade.")
    valid = False

if midterm < MIN_GRADE or midterm > MIDTERM_MAX:
    print("Invalid midterm grade.")
    valid = False

if final_exam < MIN_GRADE or final_exam > FINAL_MAX:
    print("Invalid final exam grade.")
    valid = False

# Process and output
if valid:
    total = assignment + midterm + final_exam
    print(f"The student's final grade is {total:.2f}%")
else:
    print("Final grade cannot be calculated.")
