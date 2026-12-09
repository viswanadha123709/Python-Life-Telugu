
# Python Dictionaries and Dictionary Methods

## Introduction

A Dictionary is a built-in data structure in Python
used to store data in key-value pairs.

Each key is associated with a value.

Dictionaries are useful when we want to access data
using meaningful keys instead of numerical indexes.

### Important Properties of Dictionaries

- Stores data in key-value pairs.
- Mutable (can be modified).
- Keys must be unique.
- Values can be duplicated.
- Keys must be hashable (commonly strings, numbers and tuples).
- Maintains insertion order in modern Python.

### Example

```python
student = {
    "name": "Ram",
    "age": 20,
    "branch": "CSE"
}

print(student)
```

Output:

```text
{'name': 'Ram', 'age': 20, 'branch': 'CSE'}
```

---

## 1. Creating Dictionaries

```python
# Dictionary with string keys
student = {
    "name": "Ram",
    "age": 20
}

# Dictionary with integer keys
data = {
    1: "Python",
    2: "Java"
}

# Empty dictionary
temp = {}

# Dictionary with different data types
info = {
    "name": "Python",
    "version": 3.13,
    "is_easy": True
}
```

---

## 2. Accessing Dictionary Elements

We can access values using their keys.

### Using Square Brackets

```python
student = {
    "name": "Ram",
    "age": 20
}

print(student["name"])
print(student["age"])
```

### Using get()

```python
student = {
    "name": "Ram",
    "age": 20
}

print(student.get("name"))
print(student.get("marks", 0))
```

**Difference:**

- `student["marks"]` raises KeyError if the key does not exist.
- `student.get("marks")` returns None if the key does not exist.
- `student.get("marks", 0)` returns 0 if the key does not exist.

---

## 3. Adding and Updating Elements

We can add new elements or update existing values.

```python
student = {
    "name": "Ram",
    "age": 20
}

# Adding an element
student["branch"] = "CSE"

# Updating an element
student["age"] = 21

print(student)
```

---

## 4. Basic Dictionary Methods

Dictionary methods are built-in functions used to
perform operations on dictionaries.

| Method | Description |
|---|---|
| keys() | Returns all keys |
| values() | Returns all values |
| items() | Returns key-value pairs |
| get() | Returns the value of a key |
| update() | Adds or updates elements |
| pop() | Removes a specified key |
| popitem() | Removes the last inserted pair |
| setdefault() | Returns a value or inserts a default |
| copy() | Creates a shallow copy |
| clear() | Removes all elements |

### Examples

```python
student = {
    "name": "Ram",
    "age": 20,
    "branch": "CSE"
}

# Returns all keys
print(student.keys())

# Returns all values
print(student.values())

# Returns key-value pairs
print(student.items())

# Returns a value
print(student.get("name"))

# Adds or updates elements
student.update({"marks": 90})

# Removes a specified key
student.pop("age")

# Removes the last inserted pair
student.popitem()

# Inserts a default value if key is missing
student.setdefault("city", "Hyderabad")

# Creates a copy
new_student = student.copy()

# Removes all elements
new_student.clear()
```

---

## 5. Iterating Through Dictionaries

We can use loops to access dictionary elements.

### Iterating Through Keys

```python
student = {
    "name": "Ram",
    "age": 20
}

for i in student:
    print(i)
```

### Iterating Through Values

```python
for i in student.values():
    print(i)
```

### Iterating Through Key-Value Pairs

```python
for key, value in student.items():
    print(key, value)
```

---

## 6. Checking Elements in Dictionaries

We can use membership operators to check whether
a key or value exists.

```python
student = {
    "name": "Ram",
    "age": 20
}

# Checking keys
print("name" in student)

# Checking values
print("Ram" in student.values())

# Checking missing keys
print("marks" not in student)
```

---

## 7. Built-in Functions Used With Dictionaries

| Function | Description |
|---|---|
| len() | Returns the number of key-value pairs |
| dict() | Creates a dictionary |
| max() | Returns the maximum key |
| min() | Returns the minimum key |

Example:

```python
d = {
    "a": 10,
    "b": 20,
    "c": 30
}

print(len(d))
print(max(d))
print(min(d))
```

---

## 8. Nested Dictionaries

A dictionary inside another dictionary is called
a nested dictionary.

```python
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

print(students["student1"]["name"])
print(students["student2"]["age"])
```

---

## 9. What I Learned

- Creating dictionaries
- Key-value pairs
- Accessing values using keys
- Adding and updating elements
- Basic dictionary methods
- Iterating through dictionaries
- Checking keys and values
- Nested dictionaries
- Dictionary frequency counting
- Using dictionaries for problem-solving

---

## 10. Practice Problems

1. Create a dictionary containing student details.
2. Add a new key-value pair.
3. Update the value of an existing key.
4. Delete an element using pop().
5. Count the frequency of each character in a string.
6. Count the frequency of elements in a list.
7. Find the key having the maximum value.
8. Find the key having the minimum value.
9. Merge two dictionaries.
10. Find duplicate elements using a dictionary.

---

## Conclusion

Dictionaries are one of the most useful data structures
in Python.

They are widely used in data processing, web development,
caching and problem-solving.

Understanding dictionaries and their methods is important
for learning advanced Python and Data Structures
and Algorithms.

Happy Coding! 🚀
