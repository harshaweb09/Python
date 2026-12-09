#Print numbers from n down to 1

def countdown(n):
  if n == 0:
    return
  print(n)
  countdown(n-1)

countdown(100)

#Calculate the factorial of a number.

def factorial(number):
  if number == 0:
    return 1
  return number * factorial(number-1)

print(factorial(5))
print(factorial(3))
print(factorial(1))
print(factorial(0))