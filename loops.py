"""
A for loop in Python is a control structure that lets you repeat a block of code
for each item in a sequence

for variable in sequence:
    # Code block runs for each item in the sequence
"""

# basic example
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)

print("---------------------------------")

for letter in "Leo":
    print(letter)

print("---------------------------------")
# range() generates a sequence of numbers

for x in range(5): # range of 5 in index
    print(x)

print("---------------------------------")

# start and end with range()
for x in range(2, 6):
    print(x)

print("---------------------------------")

for number in range(0, 10, 2):
    print(number)


    print("---------------------------------")

# else in for loops
for x in range(3):
    print(x)
else:  # this runs when loop is done
    print("Loop done!")


print("---------------------------------")

# BREAK and CONTINUE in for loops
for x in range(15):
    if x == 5:
        continue  # Skips 5 because continue goes to the next iteration
    if x == 8:
        break  # Stops loop completely
    print(x)



"""
MINI CHALLENGE
1. Ask the user to enter a number and store it in a variable called num.
2. Use a for loop with range(1, 11) to repeat 10 times (from 1 to 10).
3. Inside the loop, multiply num by the current loop value(i)
"""


# 1. Ask the user to enter a number
num = int(input("Enter a number: "))

# 2. Use a for loop with range(1, 11)
for i in range(1, 11):

    # 3. Multiply num by the current loop value
    result = num * i
    print(f"{num} x {i} = {result}")




