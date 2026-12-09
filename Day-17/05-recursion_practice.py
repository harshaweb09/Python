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

#Calculate the sum of integers from 1 to n

def sum_of_numbers(n):
  if n == 0:
    return 0
  return n + sum_of_numbers(n-1)

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(0))
print(sum_of_numbers(1))

#Calculate a number raised to a non-negative integer exponent.

def power(base,exponent):
  if exponent == 0:
    return 1
  return base * power(base,exponent-1)

print(power(2,3))
print(power(5,3))
