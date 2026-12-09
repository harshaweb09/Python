# Problem statement: Create a collection of small mathematical operations using lambda functions.

#lambda function to calculate the cube of a number
cube = lambda number: number ** 3
print(cube(2))
print(cube(5))
print(cube(3))
print()
#lambda function to check whether a number is even or odd
check_even_odd = lambda number: "Even" if number % 2 == 0 else "Odd"
print(check_even_odd(10))
print(check_even_odd(7))
print(check_even_odd(9))
print()

#lambda function to find the greater of two numbers
display_greatest = lambda num1,num2: num1 if num1 > num2 else num2
print(display_greatest(45,75))
print(display_greatest(9,-10))
print(display_greatest(0,8))
print()

#lambda function to calculate the sum of three numbers.
sum_of_three = lambda num1,num2,num3:num1+num2+num3
print(sum_of_three(1,2,3))
print(sum_of_three(3,4,5))

