
"""
WHILE LOOPS
A while loop repeats a block of code as long as condition is True.
Be careful — if the condition never becomes False, you'll get an INFINITE loop!

while condition:
    # Code block runs as long as condition is True
"""""
count = 1

while count <= 5:
    print("Count is:", count)
    count += 1  # Assignment operator which increases count each time (so the loop ends)

print("---------------------------------")

# Using break to stop the loop
number = 0

while True:  # infinite loop
    print(number)
    number += 1
    if number == 3:
        break  # stop the loop when number hits 3

print("---------------------------------")

# using continue to skip iteration
count = 0

while count < 5:
    count += 1
    if count == 3:
        continue  # skips 3
    print(count)

print("---------------------------------")

# else with while loops
# The else block runs when the loop condition becomes False (not by breaking)

count = 1
while count < 3:
    print(count)
    count += 1
else:
    print("Loop finished!")


#mini challenge

"""
MINI CHALLENGE: PASSWORD CHECKER
1. Ask the user to enter a password
2. Check if it's correct (password: "secret123")
3. If it's wrong, print "Wrong! Try again." and ask again
4. When they enter the correct password, print "Access granted!"
"""


"""
PASSWORD CHECKER USING WHILE LOOP

This program uses a while loop to repeatedly ask the user for a password.
The loop continues as long as the password is incorrect.
When the correct password ("secret123") is entered,
the loop stops and prints "Access granted!".
"""

password = ""  # Initialize the password variable as empty

# This loop will keep running while the password is NOT correct
while password != "secret123":
    password = input("Enter password: ")  # Ask the user to enter a password

    # If the password is still incorrect, display a message
    if password != "secret123":
        print("Wrong! Try again.")

# Once the correct password is entered, this line will execute
print("Access granted!")