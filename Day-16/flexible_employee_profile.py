#SyntaxError: positional argument follows keyword argument

# Problem statement: Build a function that accepts an employee's skills as positional arguments and employee information as keyword arguments.

def employee_profile(*skills,**details):
  return (skills,details)

print(employee_profile("Python", "SQL", name="Alex", age=25))
print(employee_profile("Java", "Spring Boot", "PostgreSQL", name="Sam"))
print(employee_profile(name="John", department="IT"))
print(employee_profile())