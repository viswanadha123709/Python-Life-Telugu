
# ==========================================
# 1. CREATING A DICTIONARY
# ==========================================

# Creating a dictionary
student = {
    "name": "Ram",
    "age": 20,
    "branch": "CSE"
}

print("Dictionary:", student)

# Empty dictionary
data = {}

print("Empty Dictionary:", data)

# Dictionary with different data types
info = {
    "name": "Python",
    "version": 3.13,
    "is_easy": True
}

print("Mixed Dictionary:", info)


# ==========================================
# 2. ACCESSING DICTIONARY ELEMENTS
# ==========================================

student = {
    "name": "Ram",
    "age": 20,
    "branch": "CSE"
}

# Accessing using keys
print("Name:", student["name"])
print("Age:", student["age"])

# Accessing using get()
print("Branch:", student.get("branch"))

# Accessing a missing key safely
print("Marks:", student.get("marks", 0))


# ==========================================
# 3. ADDING AND UPDATING ELEMENTS
# ==========================================

student = {
    "name": "Ram",
    "age": 20
}

# Adding a new key-value pair
student["branch"] = "CSE"

print("After Adding:", student)

# Updating an existing value
student["age"] = 21

print("After Updating:", student)

# Adding or updating using update()
student.update({"marks": 90})

print("After Update Method:", student)


# ==========================================
# 4. BASIC DICTIONARY METHODS
# ==========================================

student = {
    "name": "Ram",
    "age": 20,
    "branch": "CSE"
}

# keys() - Returns all keys
print("Keys:", student.keys())

# values() - Returns all values
print("Values:", student.values())

# items() - Returns key-value pairs
print("Items:", student.items())

# get() - Returns value of a key
print("Name:", student.get("name"))

# update() - Adds or updates elements
student.update({"age": 21})
print("After Update:", student)

# pop() - Removes a specified key
student.pop("age")
print("After Pop:", student)

# popitem() - Removes the last inserted pair
student.popitem()
print("After Popitem:", student)

# setdefault() - Returns value if key exists;
# otherwise inserts the key with a default value
student.setdefault("city", "Hyderabad")
print("After Setdefault:", student)

# copy() - Creates a shallow copy
new_student = student.copy()
print("Copied Dictionary:", new_student)

# clear() - Removes all elements
new_student.clear()
print("After Clear:", new_student)


# ==========================================
# 5. ITERATING THROUGH A DICTIONARY
# ==========================================

student = {
    "name": "Ram",
    "age": 20,
    "branch": "CSE"
}

# Iterating through keys
print("\nKeys")

for i in student:
    print(i)

# Iterating through values
print("\nValues")

for i in student.values():
    print(i)

# Iterating through key-value pairs
print("\nKey-Value Pairs")

for key, value in student.items():
    print(key, ":", value)


# ==========================================
# 6. CHECKING ELEMENTS IN A DICTIONARY
# ==========================================

student = {
    "name": "Ram",
    "age": 20,
    "branch": "CSE"
}

# Checking whether a key exists
if "name" in student:
    print("Key Found")
else:
    print("Key Not Found")

# Checking whether a value exists
if "Python" in student.values():
    print("Value Found")
else:
    print("Value Not Found")


# ==========================================
# 7. LENGTH OF A DICTIONARY
# ==========================================

student = {
    "name": "Ram",
    "age": 20,
    "branch": "CSE"
}

print("Dictionary Length:", len(student))


# ==========================================
# 8. NESTED DICTIONARY
# ==========================================

students = {
    "student1": {
        "name": "Ram",
        "age": 20
    },
    "student2": {
        "name": "Sam",
        "age": 21
    }
}

# Accessing nested dictionary elements
print(students["student1"]["name"])
print(students["student2"]["age"])


# ==========================================
# 9. SMALL PRACTICE EXAMPLES
# ==========================================

# Count frequency of each character

s = "banana"

d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print("Character Frequency:", d)


# Count frequency of list elements

arr = [10, 20, 10, 30, 20, 10]

d = {}

for i in arr:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print("Element Frequency:", d)


# Find the key with maximum value

marks = {
    "Ram": 80,
    "Sam": 95,
    "John": 75
}

ans = max(marks, key=marks.get)

print("Highest Scorer:", ans)
print("Highest Marks:", marks[ans])
