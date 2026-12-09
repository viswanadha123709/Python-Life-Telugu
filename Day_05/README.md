
# Python Strings and String Methods

## Introduction

A String is a sequence of characters enclosed within
single quotes, double quotes or triple quotes.

Strings are used to store text such as names, messages,
sentences and other textual information.

### Important Properties of Strings

- Ordered: Characters maintain their order.
- Immutable: Strings cannot be modified directly.
- Indexed: Each character has an index starting from 0.
- Supports slicing: We can access a portion of a string.
- Allows duplicate characters.

### Example

```python
s = "Python"

print(s)
```

Output:
```text
Python
```

---

## 1. Creating Strings

Strings can be created in three ways.

```python
# Single quotes
s = 'Python'

# Double quotes
s = "Python"

# Triple quotes
s = """Python Programming"""
```

---

## 2. Accessing String Characters

We can access characters using indexing.

```python
s = "Python"

print(s[0])   # P
print(s[1])   # y
print(s[-1])  # n
```

### String Slicing

Slicing is used to access a portion of a string.

Syntax:

```python
string[start:end:step]
```

Example:

```python
s = "Python"

print(s[0:3])  # Pyt
print(s[1:])   # ython
print(s[:])    # Python
print(s[::-1]) # nohtyP
```

---

## 3. String Immutability

Strings are immutable, which means we cannot modify
individual characters directly after creating a string.

```python
s = "Python"

# This gives an error:
# s[0] = 'J'

# Create a new string instead
s = "J" + s[1:]

print(s)
```

Output:
```text
Jython
```

---

## 4. Basic String Methods

String methods are built-in functions used to perform
different operations on strings.

### Case Conversion Methods

| Method | Description |
|---|---|
| upper() | Converts to uppercase |
| lower() | Converts to lowercase |
| capitalize() | Capitalizes the first character |
| title() | Capitalizes the first character of each word |
| swapcase() | Changes uppercase to lowercase and vice versa |

Example:

```python
s = "hello python"

print(s.upper())
print(s.lower())
print(s.capitalize())
print(s.title())
print(s.swapcase())
```

### Removing Spaces

| Method | Description |
|---|---|
| strip() | Removes spaces from both ends |
| lstrip() | Removes spaces from the left |
| rstrip() | Removes spaces from the right |

Example:

```python
s = "  Python  "

print(s.strip())
print(s.lstrip())
print(s.rstrip())
```

### Searching and Counting Methods

| Method | Description |
|---|---|
| find() | Returns the first index of a substring, or -1 |
| index() | Returns the first index of a substring, or raises ValueError |
| count() | Counts occurrences |
| startswith() | Checks the beginning of a string |
| endswith() | Checks the ending of a string |

Example:

```python
s = "python programming"

print(s.find("python"))
print(s.index("programming"))
print(s.count("m"))
print(s.startswith("python"))
print(s.endswith("ing"))
```

### Replacing and Splitting Methods

| Method | Description |
|---|---|
| replace() | Replaces a substring |
| split() | Splits a string into a list |
| join() | Joins iterable elements into a string |

Example:

```python
s = "I love Java"

print(s.replace("Java", "Python"))

s = "apple,banana,mango"

arr = s.split(",")

print(arr)

s = " ".join(arr)

print(s)
```

### Checking Methods

| Method | Description |
|---|---|
| isalpha() | Checks whether all characters are alphabets |
| isdigit() | Checks whether all characters are digits |
| isalnum() | Checks whether all characters are letters or digits |
| islower() | Checks lowercase |
| isupper() | Checks uppercase |
| isspace() | Checks whitespace characters |

Example:

```python
s = "Python123"

print(s.isalpha())
print(s.isdigit())
print(s.isalnum())
print(s.islower())
print(s.isupper())
print("   ".isspace())
```

---

## 5. Built-in Functions Used With Strings

| Function | Description |
|---|---|
| len() | Returns the length of a string |
| str() | Converts a value into a string |

Example:

```python
s = "Python"

print(len(s))

num = 123
s = str(num)

print(s)
```

---

## 6. String Operators

| Operator | Description |
|---|---|
| + | Concatenation |
| * | Repetition |
| in | Checks whether substring exists |
| not in | Checks whether substring does not exist |

Example:

```python
a = "Hello"
b = "World"

print(a + b)
print(a * 3)
print("H" in a)
print("P" not in a)
```

---

## 7. String Formatting

String formatting is used to insert variables into strings.

### Using f-strings

```python
name = "Ram"
age = 20

print(f"My name is {name} and my age is {age}")
```

### Using format()

```python
name = "Ram"

print("Hello {}".format(name))
```

---

## 8. Iterating Through Strings

We can access each character using loops.

### Using For Loop

```python
s = "Python"

for i in s:
    print(i)
```

### Using Index

```python
s = "Python"

for i in range(len(s)):
    print(s[i])
```

---

## 9. What I Learned

- Creating strings
- Accessing characters using indexing
- Positive and negative indexing
- String slicing
- String immutability
- Basic string methods
- Searching and replacing characters
- Splitting and joining strings
- Checking string contents
- String formatting
- Iterating through strings

---

## 10. Practice Problems

1. Reverse a string.
2. Check whether a string is a palindrome.
3. Count vowels and consonants.
4. Count the number of words in a sentence.
5. Count the frequency of a character.
6. Convert a string into uppercase.
7. Remove all spaces from a string.
8. Find the first occurrence of a character.
9. Check whether two strings are anagrams.
10. Find the frequency of every character.

---

## Conclusion

Strings are one of the most important data types in Python.

They are widely used in text processing, web development,
data processing and problem-solving.

Understanding string methods and operations is important
for building a strong Python foundation.

Happy Coding! 🚀
