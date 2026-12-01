students = set()

def get_student_id():
  while True:
    student_id = input("\nEnter student ID: ").strip().upper()
    if not student_id:
      print("Student ID cannot be empty.")
    else:
      return student_id

def display_menu():
  print("\n========== STUDENT REGISTRATION SYSTEM ==========\n")
  print("1. Register Student")
  print("2. View Registered Students")
  print("3. Check Student Registration")
  print("4. Cancel Registration")
  print("5. View Total Registrations")
  print("6. Exit")

def get_choice():
  while True:
    try:
      choice = int(input("\nChoose an option: "))
      if 1 <= choice <= 6:
        return choice
      else:
        print("\nInvalid choice! Please select an option from 1 to 6.")
    except ValueError:
      print("\nInvalid input! Please enter a number from 1 to 6.")

def exit_app():
  print("\n" + "=" * 50)
  print("   Thank you for using Student Registration System!")
  print("       Your session has ended successfully.")
  print("          Have a great day!")
  print("=" * 50 + "\n")

def register_student():
  student_id = get_student_id()
  if student_id in students:
    print(f"\nStudent {student_id} is already registered!")
  else:
    students.add(student_id)
    print(f"\nStudent {student_id} registered successfully!")

def view_total_registrations():
  print(f"\nTotal Registrations: {len(students)}")

def view_registered_students():
  print("\n========== REGISTERED STUDENTS ==========\n")
  if not students:
    print("No students registered yet.")
  else:
    for student in students:
      print(student)
    view_total_registrations()

def check_student_registration():
  student_id = get_student_id()
  if student_id in students:
    print(f"\n{student_id} is registered for the workshop.")
  else:
    print(f"\n{student_id} is not registered for the workshop.")

def cancel_student_registration():
  student_id = get_student_id()
  if student_id in students:
    students.remove(student_id)
    print(f"\nRegistration for {student_id} cancelled successfully!")
  else:
    print(f"\n{student_id} is not registered for the workshop.")

while True:
  display_menu()
  choice = get_choice()
  if choice == 1:
    register_student()
  elif choice == 2:
    view_registered_students()
  elif choice == 3:
    check_student_registration()
  elif choice == 4:
    cancel_student_registration()
  elif choice == 5:
    view_total_registrations()
  elif choice == 6:
    exit_app()
    break