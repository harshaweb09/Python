#Different quotes
name = 'Prajal'
print(name)

gender = "Male"
print(gender)

text = """Pyhton is my favourite 
programing language"""
print(text)

#positive indexing

text = "python"
print(text[0])

#negative indexing

text = "python"
print(text[-1])

#slicing

text = "python"
print(text[:])
print(text[::])
print(text[::-1])
print(text[2:])
print(text[:4])
print(text[2:5])
print(text[1:5:2])
print(text[5:1:-2])

#IndexError

# text = "python"
# print(text[-10])

#SyntaxError

# text = "python"
# print(text[0] = "J")

#length 

text = "python"

print(len(text))
print(type(text))

#concatenation

name = "Harsha"
age = 20

print(f"{name} is {age} years old")
print(name+" is " + str(age) + " years old")

#repetition

seperator = "-" * 22
print(seperator)

star = "*"
stars = star * 10

print(stars)