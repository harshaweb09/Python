def add(num1,num2):
  return f"Addition of {num1} and {num2} : {num1+num2}"
def subtract(num1,num2):
  return f"Subtraction of {num1} and {num2} : {num1-num2}"
def multiply(num1,num2):
  return f"Multiplication of {num1} and {num2} : {num1*num2}"
def divide(num1,num2):
  try:
    return f"Division of {num1} and {num2} : {num1/num2}"
  except ZeroDivisionError:
    return "A number cannot be divided by zero"