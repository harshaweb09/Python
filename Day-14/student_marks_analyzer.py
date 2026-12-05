# Student Marks Analyzer
# Problem statement: You are given a collection of student marks. Create a Python program that processes the marks and produces different results using list comprehensions.

marks = [45, 78, 32, 90, 55, 28, 85, 66, 39, 100]
print(f"\nOriginal marks: {marks}")

# Create a new list containing the grades:
# - 90 or above: "A"
# - 75–89: "B"
# - 40–74: "C"
# - Below 40: "F"

def marks_grading(mark):
  if mark >= 90:
    return "A"
  elif mark >= 75:
    return "B"
  elif mark >= 40:
    return "C"
  else:
    return "F"

student_grades = [marks_grading(mark) for mark in marks]

print(f"\nStudent Grades: {student_grades} \n")