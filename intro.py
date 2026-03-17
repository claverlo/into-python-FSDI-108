# ctl + s to save file
# up on arrow key in terminal for previous line



print("Hello World from Python") # No semi colon needed
print(2) # printing number
print(5 + 3)# print result
print (True)

"""
This is a multi-line comment (docsting)
Triple quotes let you write longer explinations.
"""
# --- VARIABLES AND CONATENATION ---

name = "Leo"
age = 41
print(name,age) #Prints variable
# Fix it- cast age to string using str()
print("My name is " + name + " and I am " + str(age) + " years old.")

name = "Michale"
age = 30
middle_name = "Javier"
last_name = "Flores"
found = False  # Boolean variable

print(name)
print("My name is " + name + " and I am " + str(age) + " years old.")
print("Did he show up to class? " + str(found))
# MINICHALLENGE 1

# MINI CHALLENGE


name = "Leo"
age = 41
city = "San Diego"
hobby = "walking" 

# Tell the story
print("My name is " + name + ".")
print("I am " + str(age) + " years old.")
print("I live in " + city + ".")
print("I love " + hobby + " every day.")
print("One day, " + name + " became a great programmer.")


# F-string
# Cleaner way to format strings
work = "sdgku"
job = "professor"
# start with f"" variable in {}
print(f"I work at {work} my job is {job}!")

# Multi-line f-string
print(f"""
my name is {name} {middle_name} {last_name}
I like python!
    Type    indentations
""")

# type function

print(type(name))
print(type(age))
print(type(found))

# casting (changing data types)
print(20 + int("20"))
print(20 + age)
print(20 + 2.98)

# User input
# input() lets the user type values into the terminal
user_name = input("Enter your name: ")
print(f"Hello, {user_name}")


# input() always returns a string
print(input("Enter your age: "))

# Example: converting input to int
new_age = int(input("Enter your age: "))
print(age + new_age)

# --- Mini Challenge 2 ---

"""
Pizza Calculator
- Ask how many slices of pizza and how many people.
- Use math operators to calculate slices per person.
- Show the result with an f-string.
"""

slices = int(input("How many slices of pizza? "))
people = int(input("How many people? "))

slices_per_person = slices / people

print(f"Each person gets {slices_per_person} slices of pizza")

