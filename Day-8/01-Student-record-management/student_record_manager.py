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
    print("\n" + "=" * 65)
    print("           Thank you for using Student Record Manager!")
    print("    Your session has ended safely after saving all records.")
    print("=" * 65 + "\n")

def is_duplicate_student(student_id):
  for student in students:
    if student["student_id"] == student_id:
      return True
  return False
  
while True:
  display_main_menu()
  choice = get_menu_choice()
  if choice == 1:
    print("Feature coming soon")
  elif choice == 2:
    print("Feature coming soon")
  elif choice == 3:
    print("Feature coming soon")
  elif choice == 4:
    print("Feature coming soon")
  elif choice == 5:
    print("Feature coming soon")
  elif choice == 6:
    exit_application()  
    break