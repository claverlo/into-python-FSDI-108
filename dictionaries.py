# store data in KEY:VALUE pairs
# think of them as a realife dictionary (word -> definition)
# They require curly brackets { }

student = {
    "name": "Leomar",
    "age": 41,
    "major": "Computer information system"
}

print(student)

# Accessing Items/ 2 ways
print(student["name"]) # will print = Leomar
print(student.get("major")) # will print = major


# Adding new items
student["graduation_year"] = 2025 # will add graduation_year = 2025 
print (student)


# Changing Values
student["age"] = 30
print(student)

# Removing Items
student.pop("major") #w will remvoe the = major
print(student)


# Check if KEY exists
if "name" in student:
    print("Key 'name' exists in the dictionary!") # study this one how it works!!!!!!!!!!!!!!!!!!



# Nested Dictoinary
students = {
    "student1": {"name": "Leo", "age": 23},# will print = Leo
    "student2": {"name": "alex", "age": 26} 
}

print(students["student1"]["name"])# will print = Leo



"""
MINI CHALLENGE - Student Report Card
You need to store and analyze a student's grades.

1. create a dictionary called "report_card" with keys:
    - "name"
    - "subject"
    - "grades" (use a tuple with 3 numbers)
# EXAMPLE: {"name":"Leo", ... "grades":(90,85,88)}
2. Print the student's name and subject.
3. Calculate the average of the 3 grades (HINT: use sum() and len())
4. Add a new key called "average" with the calculated result.
5. If the average is 90 or above -> print "EXCELLENT!"
   If between 70 and 89 -> print "Good Job"
   otherwise -> print "Needs Improvement"
6. remove the "subject" key and print the updated dictionary
"""

report_card = {                  # created the report card
    "name": "Leomar",
    "subject": "Math",
    "grades": (90, 85, 88)
}


print(report_card["name"])
print(report_card["subject"])          # Print the student's name and subject


average = sum(report_card["grades"]) / len(report_card["grades"]) # average of the 3 grades


report_card["average"] = average   # the average of the score 


if average >= 90:
    print("Excellent!")
elif average >= 70:
# 70 <= average <= 89:  # average and print result
    print("Good Job!")
else:
    print("Needs improvement")


report_card.pop("subject") # i  Remove the "subject" key and print the updated dictionary
print(report_card)
