
# Named constant
NUMBER_OF_GRADES = 3

# Input
grade1 = float(input("Enter the first grade: "))
grade2 = float(input("Enter the second grade: "))
grade3 = float(input("Enter the third grade: "))

# Process
average = (grade1 + grade2 + grade3) / NUMBER_OF_GRADES

# Output
print(f"The student's grade is {average:.2f}")
