#no arguments
greet = lambda: "Hello bachoo"
print(greet())

#One argument
square = lambda number: number *number
print(square(5))

#Multiple arguments
add = lambda a,b: a + b
print(add(10,80))

#with conditional expression 
check_number = lambda number: "Positive" if number > 0 else "Negative" if number < 0 else "Zero"
print(check_number(-10))
print(check_number(0))
print(check_number(50))