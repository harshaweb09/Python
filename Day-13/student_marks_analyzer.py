# Student Marks Analyzer
# Problem statement: You are given a collection of student marks. Create a Python program that processes the marks and produces different results using list comprehensions.

marks = [45, 78, 32, 90, 55, 28, 85, 66, 39, 100]
print(f"\nOriginal marks: {marks}")

#Create a new list containing only students who passed (marks greater than or equal to 45).
passed_students = [mark for mark in marks if mark >= 45]
print(f"\nPassed Students: {passed_students}")

#Create a new list containing students who failed (marks below 45).
failed_students = [mark for mark in marks if mark < 45]
print(f"\nFailed Students: {failed_students}")

#Create a new list containing only distinction marks (marks greater than or equal to 75).
distinction_marks = [mark for mark in marks if mark >= 75]
print(f"\nDistinction Marks: {distinction_marks}")

#Create a new list containing the square of every mark.
squared_marks = [mark ** 2 for mark in marks]
print(f"\nSquared Marks: {squared_marks} \n")