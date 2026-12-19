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

#string methods


#case conversion methods

text = "PYtHon language"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())
print(text.swapcase())


#remove white space

text = "      python       "

print(text.strip())
print(text.lstrip())
print(text.rstrip())


#check beginning and ending

text = "python"

print(text.startswith("py"))
print(text.startswith("Py"))
print(text.endswith("on"))
print(text.endswith("n"))


#membership checking

text = "python"

print("o" in text)
print("o" not in text)
print("J" not in text)


#replace text

text = "My favourite programming language is python"

print(text)
print(text.replace("python","java"))


#finding in text

text = "My favourite programming language is python"

print(text.count("a"))
print(text.find("python"))
print(text.find("java"))
print(text.index("python"))
# print(text.index("java")) #index Error


#splitting string

text = "Python Java C++"

languages = text.split()
print(languages)

text = "Mango,Banana,Apple"

fruits = text.split(",")
print(fruits)

#join text

print((", ").join(languages))
print((" ").join(fruits))