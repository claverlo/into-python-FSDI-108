'''The if block runs only if the condition evalueates to true.
If the condition is False, the else block runs instead.
You can also add elif (else if) blocks to check multiple conditions in sequence.
if condition:
    - Code block runs if condition is True
elif another_condition:
    - Code block runs if the first condition is False and this condition is True
else: 
    - Code block runs if none of the above conditions are True

'''

# Check if x is positive, zero, or negative

x = 10

# If x is greater than 0
if x > 0:
    print("x is positive")

# If x is exactly 0
elif x == 0:
    print("x is zero")

# If none of the above (x is less than 0)
else:
    print("x is negative")


# Short Hand IF Statements

# If x is greater than 5, print message
if x > 5:
    print("x is greater than 5")

# short hand if...else

# Check if x is even or odd
if x % 2 == 0:
    print("Even")
else:
    print("Odd")

    
# nested if Statements

if x > 0:
    if x < 20:    # both of this myust be true in order to work
        print("x is a positive number less than 20")

        # combining conditions

age = 18

if age >= 18 and age <= 21:
    print("You are between 18 and 21 years old")




"""
MINI CHALLENGE

1. ask user to enter today's temperature in ferenheit and store it in a variable called temperature
2. use i-elif-else statements to classify the temperature:
    If temp >= 86, print "It's hot outside!"
    If temp >= 68, and temp < 86, print "The weather is nice."
    If temp >= 50 and temp < 68, print "It's a bit chilly"
    otherwise, print "Its Cold." (else)
3. Create a variable called jacket:
    Set it to True if temp < 59, otherwise False.
4. Bonus: If jacket is True, print "Better wear a jacket!", otherwise print "No jecket needed"
"""


# Ask user for temperature (in Fahrenheit)
temperature = int(input("Enter today's temperature: "))

# Classify the temperature
if temperature >= 86:
    print("It's hot outside!")
elif temperature >= 68 and temperature < 86:
    print("The weather is nice.")
elif temperature >= 50 and temperature < 68:
    print("It's a bit chilly")
else:
    print("Its Cold.")

# Create jacket variable (True if temp < 59)
jacket = temperature < 59

# Bonus
if jacket:
    print("Better wear a jacket!")
else:
    print("No jacket needed")
