
# ==========================================
# PYTHON FILE HANDLING AND ERROR HANDLING
# ==========================================


# ==========================================
# PART 1: FILE HANDLING
# ==========================================

# 1. Creating and Writing a File

f = open("sample.txt", "w")

f.write("Hello Python!\n")
f.write("Learning File Handling.")

f.close()


# 2. Reading a File

f = open("sample.txt", "r")

data = f.read()

print("File Content:")
print(data)

f.close()


# 3. Reading Line by Line

f = open("sample.txt", "r")

for line in f:
    print(line)

f.close()


# 4. readline() - Reads One Line

f = open("sample.txt", "r")

print(f.readline())
print(f.readline())

f.close()


# 5. readlines() - Returns All Lines as a List

f = open("sample.txt", "r")

lines = f.readlines()

print(lines)

f.close()


# 6. Appending Data

f = open("sample.txt", "a")

f.write("\nLearning Python is easy.")

f.close()


# 7. Using with Statement

# Automatically closes the file.

with open("sample.txt", "r") as f:
    data = f.read()
    print(data)


# 8. Writing Multiple Lines

lines = ["Apple\n", "Banana\n", "Mango\n"]

with open("fruits.txt", "w") as f:
    f.writelines(lines)


# 9. Checking File Position - tell()

with open("sample.txt", "r") as f:
    print("Position:", f.tell())

    f.read(5)

    print("Position After Reading:", f.tell())


# 10. Changing File Position - seek()

with open("sample.txt", "r") as f:
    f.seek(0)

    print(f.read(5))


# 11. Reading and Writing Together - r+

with open("sample.txt", "r+") as f:
    data = f.read()
    print("Existing Data:", data)

    f.write("\nNew Content")


# 12. Binary File Handling

# wb = Write Binary
# rb = Read Binary

with open("sample.txt", "rb") as f:
    data = f.read()

    print("Binary Data:", data)


# 13. File Exists Check

import os

if os.path.exists("sample.txt"):
    print("File Exists")
else:
    print("File Does Not Exist")


# 14. Getting File Size

if os.path.exists("sample.txt"):
    print("File Size:", os.path.getsize("sample.txt"), "bytes")


# 15. Renaming a File

# os.rename("old.txt", "new.txt")


# 16. Deleting a File

# os.remove("sample.txt")


# 17. Creating a Directory

# os.mkdir("myfolder")


# 18. Listing Files and Folders

print("Current Directory Files:", os.listdir("."))


# ==========================================
# PART 2: ERROR HANDLING
# ==========================================

# 19. Basic try-except

try:
    a = 10
    b = 0

    ans = a / b

    print(ans)

except:
    print("An Error Occurred")


# 20. Handling Specific Exceptions

try:
    a = 10
    b = 0

    ans = a / b

except ZeroDivisionError:
    print("Cannot Divide By Zero")


# 21. Multiple Except Blocks

try:
    num = int("abc")
    ans = 10 / num

except ValueError:
    print("Invalid Number")

except ZeroDivisionError:
    print("Cannot Divide By Zero")


# 22. Handling Multiple Exceptions Together

try:
    num = int("abc")

except (ValueError, TypeError):
    print("Invalid Input")


# 23. Using else

# else executes when no exception occurs.

try:
    ans = 10 / 2

except ZeroDivisionError:
    print("Cannot Divide By Zero")

else:
    print("Result:", ans)


# 24. Using finally

# finally executes whether an exception occurs or not.

try:
    ans = 10 / 0

except ZeroDivisionError:
    print("Error Occurred")

finally:
    print("Execution Completed")


# 25. Raising an Exception

try:
    age = -5

    if age < 0:
        raise ValueError("Age Cannot Be Negative")

except ValueError as e:
    print("Error:", e)


# 26. Exception Object

try:
    num = int("hello")

except ValueError as e:
    print("Exception:", e)


# 27. Custom Exception

class InvalidAgeError(Exception):
    pass


try:
    age = 15

    if age < 18:
        raise InvalidAgeError("Age Must Be 18 Or Above")

except InvalidAgeError as e:
    print("Custom Error:", e)


# ==========================================
# PART 3: FILE HANDLING WITH ERROR HANDLING
# ==========================================

# 28. Handling File Not Found Error

try:
    with open("unknown.txt", "r") as f:
        print(f.read())

except FileNotFoundError:
    print("File Not Found")


# 29. Handling File Operations Safely

try:
    with open("sample.txt", "r") as f:
        data = f.read()

        print(data)

except FileNotFoundError:
    print("File Does Not Exist")

except PermissionError:
    print("Permission Denied")

except OSError as e:
    print("File Error:", e)


# 30. Writing Data Safely

try:
    with open("output.txt", "w") as f:
        f.write("Python File Handling")

except OSError as e:
    print("Unable To Write File:", e)


# ==========================================
# PART 4: IMPORTANT EXCEPTION TYPES
# ==========================================

# ZeroDivisionError
# ValueError
# TypeError
# IndexError
# KeyError
# NameError
# FileNotFoundError
# PermissionError
# ModuleNotFoundError
# ImportError
# AttributeError
# RuntimeError


print("Program Completed")
