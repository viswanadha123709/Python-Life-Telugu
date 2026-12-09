
# Python Lists and List Methods

## Introduction

A List is a built-in data structure in Python used to
store multiple elements in a single variable.

Lists are:
- Ordered
- Mutable (can be modified)
- Allow duplicate elements
- Allow different data types
- Indexed starting from 0

### Example

```python
arr = [10, 20, 30, 40, 50]

print(arr)
```

Output:
```text
[10, 20, 30, 40, 50]
```

---

## 1. Creating Lists

```python
# Integer list
arr = [10, 20, 30]

# String list
names = ["Ram", "Sam", "John"]

# Mixed data types
data = [10, "Python", 20.5, True]

# Empty list
temp = []
```

---

## 2. Accessing List Elements

We can access list elements using indexes.

```python
arr = [10, 20, 30, 40, 50]

print(arr[0])   # First element
print(arr[1])   # Second element
print(arr[-1])  # Last element
```

### List Slicing

Slicing is used to access a specific portion of a list.

```python
arr = [10, 20, 30, 40, 50]

print(arr[0:3])
print(arr[1:])
print(arr[:])
```

---

## 3. Updating List Elements

Lists are mutable, so we can change their elements.

```python
arr = [10, 20, 30]

arr[1] = 100

print(arr)
```

Output:
```text
[10, 100, 30]
```

---

## 4. Basic List Methods

List methods are built-in functions used to perform
operations on lists.

| Method | Description |
|---|---|
| append() | Adds an element at the end |
| insert() | Adds an element at a specific index |
| extend() | Adds multiple elements |
| remove() | Removes a specified element |
| pop() | Removes and returns an element |
| index() | Returns the index of an element |
| count() | Counts occurrences of an element |
| sort() | Sorts the list |
| reverse() | Reverses the list |
| copy() | Creates a shallow copy |
| clear() | Removes all elements |

### Examples

```python
arr = [10, 20, 30]

arr.append(40)
print(arr)

arr.insert(1, 15)
print(arr)

arr.extend([50, 60])
print(arr)

arr.remove(15)
print(arr)

arr.pop()
print(arr)

print(arr.index(20))

print(arr.count(20))

arr.sort()
print(arr)

arr.reverse()
print(arr)

new_arr = arr.copy()

arr.clear()
print(arr)
```

---

## 5. Built-in Functions Used With Lists

| Function | Description |
|---|---|
| len() | Returns the number of elements |
| min() | Returns the smallest element |
| max() | Returns the largest element |
| sum() | Returns the sum of elements |
| sorted() | Returns a new sorted list |

### Example

```python
arr = [10, 20, 30, 40, 50]

print(len(arr))
print(min(arr))
print(max(arr))
print(sum(arr))
print(sorted(arr))
```

---

## 6. Iterating Through Lists

We can access elements using loops.

### Using For Loop

```python
arr = [10, 20, 30]

for i in arr:
    print(i)
```

### Using Index

```python
arr = [10, 20, 30]

for i in range(len(arr)):
    print(arr[i])
```

---

## 7. Membership Operators

We can check whether an element exists in a list
using `in` and `not in`.

```python
arr = [10, 20, 30, 40]

print(20 in arr)
print(50 not in arr)
```

---

## 8. Nested Lists

A list inside another list is called a nested list.

```python
arr = [
    [10, 20],
    [30, 40],
    [50, 60]
]

print(arr[0])
print(arr[1][0])
```

---

## 9. What I Learned

- Creating lists
- Accessing elements using indexes
- Positive and negative indexing
- List slicing
- Updating list elements
- Basic list methods
- Iterating through lists
- Checking elements using membership operators
- Nested lists
- Built-in functions used with lists

---

## 10. Practice Problems

1. Create a list of 10 numbers.
2. Find the length of a list.
3. Find the sum of all elements.
4. Find the largest and smallest elements.
5. Count even and odd numbers.
6. Reverse a list without using reverse().
7. Find the second-largest element.
8. Remove duplicate elements.
9. Search for an element in a list.
10. Find the frequency of each element.

---

## Conclusion

Lists are one of the most important data structures
in Python.

They are widely used in programming, problem-solving
and Data Structures and Algorithms (DSA).

Understanding lists and their methods is an important
step towards learning advanced Python concepts.

Happy Coding! 🚀
