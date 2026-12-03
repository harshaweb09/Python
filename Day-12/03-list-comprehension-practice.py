#Convert names to uppercase

names = ["harsha","rahul","arjun"]

uppercase_names = [name.upper() for name in names]

print(names)
print(uppercase_names)

#list comprehension is a concise way for creating new list from existing iterable by tranforming or filtering

#List comprehensions with conditions(filtering)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#filtering even numbers

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)