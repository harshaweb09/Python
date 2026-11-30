students = []

def display_main_menu():
  print("\n========== STUDENT RECORD MANAGER ==========\n")
  print("1.Add Student")
  print("2.View All Students")
  print("3.Search Student")
  print("4.Update Student")
  print("5.Delete Student")
  print("6.Exit")

def get_menu_choice():
  while True:
    try:
      choice = int(input("\nChoose an option :  "))
      if 1 <= choice <= 6:
        return choice
      else:
        print("\nInvalid choice! Please select an option from 1 to 6.\n")
    except ValueError:
      print("\nInvalid input! Please enter a number from 1 to 6.\n")

def exit_application():
    print("\n" + "=" * 50)
    print("   Thank you for using Student Record Manager!")
    print("      Your session has ended safely.")
    print("=" * 50 + "\n")

def is_duplicate_student(student_id):
  for student in students:
    if student["student_id"] == student_id:
      return True
  return False

def get_unique_student_id():
  while True:
    student_id = input("\nEnter student ID: ").strip().upper()
    
    if not student_id:
        print("Student id cannot be empty.")
    elif is_duplicate_student(student_id):
      print("This Student ID already exists. Try another ID.")
    else:
      return student_id

def get_student_id():
  while True:
    student_id = input("\nEnter student ID: ").strip().upper()

    if not student_id:
        print("Student id cannot be empty.")
    else:
      return student_id

def input_text_and_validate(prompt):
  while True:
    text = input(f"Enter student {prompt}: ").strip()
    if not text:
      print(f"{prompt} cannot be empty.")
      continue
    if prompt == "Name":
      return text.title()
    elif prompt == "Course":
      return text.upper()

def get_student_age():
  while True:
    try:
      age = int(input("Enter student age: "))
      if age > 0:
        return age
      else:
        print("Age must be positive.")
    except ValueError:
      print("Invalid input! Please enter a valid Integer" )

def get_student_marks():
  while True:
    try:
      marks = float(input("Enter student marks: "))
      if 0 <= marks <= 100:
        return marks
      else:
        print("Marks must be between 0 and 100.")
    except ValueError:
      print("Invalid input! Please enter a valid number." )

def add_student():
  student_id = get_unique_student_id()
  name = input_text_and_validate("Name")
  course = input_text_and_validate("Course")
  age = get_student_age()
  marks = get_student_marks()

  students.append({"student_id":student_id,"name":name,"age":age,"course":course,"marks":marks})

  print("\nStudent registered successfully!")

def view_students():
  print("\n========== ALL REGISTERED STUDENTS ==========")
  if not students:
    print("\nNo student records found. Please register a student first.")
  else:
    print("\n"
    f"{'Student ID':<12} "
    f"{'Student Name':<20} "
    f"{'Age':<6} "
    f"{'Course':<10} "
    f"{'Marks':<6} "
    )
    print("-"*60)
    for student in students:
      print(
      f"{student['student_id']:<12} "
      f"{student['name']:<20} "
      f"{student['age']:<6} "
      f"{student['course']:<10} "
      f"{student['marks']:<6} "
      )
    print("-"*60)
    print(f"\nTotal Students: {len(students)}")

def search_student():
  print("\n========== SEARCH STUDENT ==========")
  if not students:
    print("\nNo student records found. Please register a student first.")
    return
  student_id = get_student_id()
  for student in students:
    if student_id == student['student_id']:
      print(f"\nStudent ID : {student['student_id']}")
      print(f"Student Name : {student['name']}")
      print(f"Age : {student['age']}")
      print(f"Course : {student['course']}")
      print(f"Marks : {student['marks']}")
      return
  print(f"\nStudent with ID {student_id} was not found.")
  print(f"Please check the Student ID and try again.\n")

def remove_student():
  print("\n========== DELETE STUDENT ==========")
  if not students:
    print("No student records found.")
  else:
    student_id = get_student_id()
    for student in students:
      if student_id == student['student_id']:
        students.remove(student)
        print(f"Student {student_id} has been deleted successfully!")
        return
    print(f"\nStudent with ID {student_id} was not found.")

def actual_student_update(student):
  while True:
    print("1. Update Name")
    print("2. Update Age")
    print("3. Update Course")
    print("4. Update Marks")
    print("5. Back to Main Menu")

    try:
      choice = int(input("\nChoose a number based on what to update: "))
      if 1 <= choice <= 5:
        if choice == 1:
          name = input_text_and_validate("Name")
          student['name'] = name
        elif choice == 2:  
          age = get_student_age()
          student['age'] = age
        elif choice == 3:  
          course = input_text_and_validate("Course")
          student['course'] = course
        elif choice == 4:
          marks = get_student_marks()
          student['marks'] = marks
        elif choice == 5:
          print("Returning to main menu.")
          return
        print("\nStudent details updated successfully!\n")
        return
      else:
        print("\nInvalid choice! Select an option from 1 to 5.\n")
        continue
    except ValueError:
      print("\nInvalid input! Enter a valid Integer")

def update_student():
    print("\n========== UPDATE STUDENT ==========")

    if not students:
        print("No student records found.")
        return

    student_id = get_student_id()

    for student in students:
      if student_id == student['student_id']:
        print("\nStudent found!")
        print(f"Student ID   : {student['student_id']}")
        print(f"Student Name : {student['name']}")
        print(f"Age          : {student['age']}")
        print(f"Course       : {student['course']}")
        print(f"Marks        : {student['marks']}")
        print("\n")

        actual_student_update(student)
        return

    print(f"\nStudent with ID {student_id} was not found.")          

while True:
  display_main_menu()
  choice = get_menu_choice()
  if choice == 1:
    add_student()
  elif choice == 2:
    view_students()
  elif choice == 3:
    search_student()
  elif choice == 4:
    update_student()
  elif choice == 5:
    remove_student()
  elif choice == 6:
    exit_application()  
    break