# Problem statement: Build a program that accepts mathematical operations as functions and executes them using a common processor.

def addition(num1,num2):
  return num1+num2

def subtraction(num1,num2):
  return num1-num2

def multiplication(num1,num2):
  return num1*num2

def division(num1,num2):
  try:
    return num1/num2
  except  ZeroDivisionError:
    return "Number cannot be zero"

def process_operation(function,num1,num2):
  return function(num1,num2)

print(process_operation(addition,10,2))
print(process_operation(subtraction,10,2))
print(process_operation(multiplication,10,2))
print(process_operation(division,10,2))
print(process_operation(division,10,0))
print(process_operation(lambda a,b: a**b,2,3))