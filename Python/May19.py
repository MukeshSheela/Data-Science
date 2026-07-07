# # Dict 
# # Dict is a collection which is unordered, changeable and indexed. In Python dictionaries are written with curly brackets, and they have keys and values.
# # # Create a Dictionary
# # thisdict = {
# #   "brand": "Ford",
# #   "model": "Mustang",
# #   "year": 1964
# # }

# # student = {
# #     "name": "Guchchi",
# #     "class": "3rd year",
# #     "age": 15,
# #     "roll_no": 23,
# #     "branch": "CSE"
# # }
# # print(student)
# # print(student["name"])
# # print(student.values())
# # print(student.keys())
# # print(student.items())
# # print(student.get("name"))
# # print(student["age"])
# # print(student["name"])
# # student["name"] = "Guchchi Saini" 
# # print(student["name"])
# # print(student)

# # student.pop("age") # removes the key "age" and its value from the dictionary
# # print(student)

# car={
#     "brand": "Honda",
#     "model": "2025",
#     # "year": 2026,
#     "owner": "Chintu",
#     "carname" : ["Honda city","Honda civic","Honda amaze",""]
# }
# # car["brand"] = "Tata" # This is the correct way to modify a dictionary value
# # car["car_name"]= "Safari" # This is the correct way to add a new key-value pair to a dictionary
# # print(car)
# # print(car["carname"])
# # x=car.setdefault("color", "white") # returns the value of the "color" key, if the key does not exist, it inserts the key with the specified value
# # print(x) # Output: white
# # print(car) # Output: {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'owner': 'Chintu', 'color': 'white'} 

# for x in car.keys():
#     print(x)

# for y in car.values():
#     print("Values:-",y)

# for x, y in car.items():
#     print(x, y)



# <<<<<<<<<<<...Set...>>>>>>>>>>>
# Set is a collection which is unordered, unchangeable*, and unindexed. In Python sets are written with curly brackets.
# *Set items are unchangeable, but you can remove items and add new items

# set={"apple", "banana", "cherry"}
# print("This is a set:-",set)
# print("This is the len of the set:-",len(set))
# set.add("orange") # adds an element to the set
# print(set)

# set.update(["grape", "melon", "kiwi",1,2,3]) # adds multiple elements to the set
# set.remove("banana") # removes the specified element from the set
# set.discard("cherry") # removes the specified element from the set, if it is present. If the element is not present, it does nothing 
# print(set)


# Python Set Operations
# s1={1,2,3,4}
# s2={3,4,5,6}
# # union 
# s3=s1.union(s2) 
# print(s1|s2)# returns a set that contains all items from both sets, duplicates are removed
# print("Union of s1 and s2:-",s3)    
# # Intersection
# s4=s1.intersection(s2)
# print(s1&s2) # returns a set that contains only the items that are present in both sets
# print("Intersection of s1 and s2:-",s4)
# # Difference
# s5=s1.difference(s2)
# print(s1-s2) # returns a set that contains the items that are present in the first set but not in the second set
# print("Difference of s1 and s2:-",s5)
# # Symmetric Difference
# s6=s1.symmetric_difference(s2)
# print(s1^s2) # returns a set that contains the items that are present in either set, but not in both sets
# print("Symmetric Difference of s1 and s2:-",s6)

# a={1,2,3}
# b={1,2,3,4,5}
# print(a.isdisjoint(b)) # returns True if two sets have a null intersection, meaning they have no common elements
# print(a.issubset(b)) # returns True if all items in the set are also    present in the specified set, otherwise returns False
# print(a.issuperset(b)) # returns True if all items in the specified set are present in the set, otherwise returns False 

# <<<<<<<<<<<<< Operators in Python >>>>>>>>>>>>
# Operators are used to perform operations on variables and values. In Python, there are several types of operators, including:
# 1. Arithmetic Operators: +, -, *, /, %, **, //
# 2. Assignment Operators: =, +=, -=, *=, /=, %=, **=, //=
# 3. Comparison Operators: ==, !=, >, <, >=, <=
# 4. Logical Operators: and, or, not
# 5. Bitwise Operators: &, |, ^, ~, <<, >>










