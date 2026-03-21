# Sets are used to store multiple items in a single variable.
# Sets are UNORDERED, UNINDEXED, and have NO DUPLICATES
# Sets are written with curly brackets { }

fruits = {"apple", "banana", "cherry"}
print(fruits)

fruits = {"apple", "banana", "cherry", "apple"}
print(fruits)  # duplicates are ignored



# check if item exists
print("banana" in fruits)

fruits.add("orange")  # add single item
print(fruits)

 

fruits.update(["kiwi", "mango"])  # updpate multiple items
print(fruits)


fruits = {"apple", "banana", "cherry"}
fruits.remove("banana")  # removes item (error if not found)
print(fruits)


fruits.discard("kiwi")  # removes item safely (no error if not found)
print(fruits)

# set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(set1.union(set2))  # combine both sets with no duplicates



print(set1.union(set2))          # combine both sets (no duplicates)
print(set1.intersection(set2))   # returns common elements
print(set1.difference(set2))     # elements in set1 but not in set2


# length
print(len(set1))

# copying sets
new_set = set1.copy()
print(new_set)

# clearing sets
set1.clear()
print(set1)
"""
MINI CHALLENGE: PARTY GUEST

1. Create two sets:
   - invited_friends = {"Alex", "Sam", "Leo", "Nina"}
   - rsvped = {"Nina", "Sam", "Jordan"}

2. Print:
   - Everyone who was invited (union)
   - Everyone who said theyre coming(rsvped)
   - Who hasnt replied yet (difference)

3. Add two new names to invited_freinds
4. one of the people cancled - remove from rsvped
5. print how many total confirmed guests are attending
6. Check if "Leo" is still coming - print a message depending of result
"""

invited_friends = {"Alex", "Ben", "Carla", "Diana"}
rsvped = {"Alex", "Ben", "Carla"}

# everyone who are invited
print(invited_friends.union(rsvped))

# everyone who said they're coming
print(rsvped)

# who hasn’t replied
print(invited_friends.difference(rsvped))

# add two new names
invited_friends.add("Ethan")
invited_friends.add("Faith")

# one person canceled
rsvped.remove("Ben")

# total confirmed guests
print(len(rsvped))

# check if Leo is coming
if "Leo" in rsvped:
    print("Leo is coming")
else:
    print("Leo is not coming")

    