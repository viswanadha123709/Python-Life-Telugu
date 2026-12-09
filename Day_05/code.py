
# ==========================================
# 1. CREATING STRINGS
# ==========================================

# Using single quotes
s = 'Python'

# Using double quotes
name = "Programming"

# Using triple quotes
msg = """Welcome to Python
String Learning"""

print(s)
print(name)
print(msg)

# Empty string
temp = ""


# ==========================================
# 2. ACCESSING STRING CHARACTERS
# ==========================================

s = "Python"

# Accessing using index
print("First Character:", s[0])
print("Second Character:", s[1])
print("Last Character:", s[-1])

# Accessing using slicing
print("First Three:", s[0:3])
print("From Second:", s[1:])
print("Complete String:", s[:])

# Step in slicing
print("Alternate Characters:", s[::2])

# Reverse a string using slicing
print("Reverse:", s[::-1])


# ==========================================
# 3. STRINGS ARE IMMUTABLE
# ==========================================

s = "Python"

# Strings cannot be modified directly.
# s[0] = 'J'  # This gives an error.

# We can create a new string
s = "J" + s[1:]

print("Updated String:", s)


# ==========================================
# 4. BASIC STRING METHODS
# ==========================================

s = "  hello python  "

# upper() - Converts to uppercase
print("Upper:", s.upper())

# lower() - Converts to lowercase
print("Lower:", s.lower())

# capitalize() - Capitalizes first character
print("Capitalize:", s.capitalize())

# title() - Capitalizes every word
print("Title:", s.title())

# swapcase() - Changes uppercase to lowercase and vice versa
print("Swapcase:", s.swapcase())

# strip() - Removes spaces from both ends
print("Strip:", s.strip())

# lstrip() - Removes spaces from left side
print("Left Strip:", s.lstrip())

# rstrip() - Removes spaces from right side
print("Right Strip:", s.rstrip())


# ==========================================
# 5. SEARCHING AND COUNTING
# ==========================================

s = "python programming"

# find() - Returns first index of substring
print("Find:", s.find("programming"))

# index() - Returns index of substring
print("Index:", s.index("python"))

# count() - Counts occurrences
print("Count:", s.count("m"))

# startswith() - Checks starting characters
print("Starts With:", s.startswith("python"))

# endswith() - Checks ending characters
print("Ends With:", s.endswith("ing"))


# ==========================================
# 6. REPLACING AND SPLITTING
# ==========================================

s = "I love Java"

# replace() - Replaces a substring
print("Replace:", s.replace("Java", "Python"))

# split() - Splits string into a list
s = "apple,banana,mango"

arr = s.split(",")

print("Split:", arr)

# join() - Joins list elements into a string
arr = ["Python", "Java", "C++"]

s = " ".join(arr)

print("Join:", s)


# ==========================================
# 7. CHECKING STRING CONTENT
# ==========================================

s = "Python123"

# isalpha() - Checks whether all characters are alphabets
print("Is Alpha:", s.isalpha())

# isdigit() - Checks whether all characters are digits
print("Is Digit:", s.isdigit())

# isalnum() - Checks whether all characters are letters or digits
print("Is Alphanumeric:", s.isalnum())

# islower() - Checks whether all cased characters are lowercase
print("Is Lower:", s.islower())

# isupper() - Checks whether all cased characters are uppercase
print("Is Upper:", s.isupper())

# isspace() - Checks whether all characters are spaces
print("Is Space:", "   ".isspace())


# ==========================================
# 8. STRING LENGTH AND OPERATIONS
# ==========================================

s = "Python"

# Length
print("Length:", len(s))

# Concatenation
a = "Hello"
b = "World"

print("Concatenation:", a + " " + b)

# Repetition
print("Repetition:", a * 3)

# Membership
print("Membership:", "Py" in s)
print("Not Membership:", "Java" not in s)


# ==========================================
# 9. STRING FORMATTING
# ==========================================

name = "Ram"
age = 20

# Using f-string
print(f"My name is {name} and my age is {age}")

# Using format()
print("My name is {} and my age is {}".format(name, age))


# ==========================================
# 10. ITERATING THROUGH STRINGS
# ==========================================

s = "Python"

# Using for loop
for i in s:
    print(i)

# Using index
for i in range(len(s)):
    print(s[i])


# ==========================================
# 11. SMALL PRACTICE EXAMPLES
# ==========================================

# Reverse a string

s = "python"
ans = s[::-1]

print("Reverse:", ans)


# Count vowels

s = "programming"
count = 0

for i in s:
    if i in "aeiouAEIOU":
        count += 1

print("Vowel Count:", count)


# Check palindrome

s = "madam"

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# Count frequency of a character

s = "banana"
ch = "a"

print("Frequency:", s.count(ch))


# Count words in a sentence

s = "Python is easy to learn"

arr = s.split()

print("Word Count:", len(arr))
