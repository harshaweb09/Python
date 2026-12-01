students = {}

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

while True:
  display_menu()
  choice = get_choice()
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
    print("Feature coming soon")