
# Python File Handling and Error Handling

## PART 1: FILE HANDLING

## 1. What is File Handling?

File handling is the process of creating, reading, writing, updating and deleting files using Python.

### Why do we need File Handling?

- To store data permanently.
- To read existing information.
- To update stored information.
- To maintain application records.
- To work with text, images and other files.

## 2. Opening a File

Python provides the `open()` function to open files.

### Syntax

```python
f = open("filename.txt", "mode")
```

Example:

```python
f = open("sample.txt", "r")
```

Here:
- `sample.txt` is the file name.
- `r` is the file mode.
- `f` is the file object.

## 3. File Modes

| Mode | Description |
|---|---|
| r | Read an existing file |
| w | Write data; creates or overwrites a file |
| a | Append data at the end |
| x | Create a new file; fails if it exists |
| r+ | Read and write an existing file |
| w+ | Read and write; creates or overwrites |
| a+ | Read and append; creates if missing |
| rb | Read a file in binary mode |
| wb | Write a file in binary mode |
| ab | Append in binary mode |

Important:
- `r` requires an existing file.
- `w` removes previous contents when opening an existing file.
- `a` preserves previous contents.
- `x` prevents accidentally overwriting an existing file.

## 4. Writing into a File

The `write()` method writes a string into a file.

```python
f = open("sample.txt", "w")

f.write("Hello Python")

f.close()
```

## 5. Reading a File

The `read()` method reads file content.

```python
f = open("sample.txt", "r")

data = f.read()

print(data)

f.close()
```

### read(size)

Reads a specified number of characters in text mode.

```python
f = open("sample.txt", "r")

print(f.read(5))

f.close()
```

## 6. Reading Line by Line

### readline()

Reads one line at a time.

```python
f = open("sample.txt", "r")

print(f.readline())

f.close()
```

### readlines()

Reads all lines and returns them as a list.

```python
f = open("sample.txt", "r")

data = f.readlines()

print(data)

f.close()
```

## 7. Writing Multiple Lines

The `writelines()` method writes multiple strings into a file.

```python
lines = ["Apple\n", "Banana\n", "Mango\n"]

with open("fruits.txt", "w") as f:
    f.writelines(lines)
```

Note: `writelines()` does not automatically add newline characters.

## 8. Appending Data

The `a` mode adds new content at the end without removing existing content.

```python
f = open("sample.txt", "a")

f.write("\nNew Content")

f.close()
```

## 9. Closing a File

The `close()` method closes an opened file.

```python
f = open("sample.txt", "r")

print(f.read())

f.close()
```

Why close files?

- Releases system resources.
- Prevents unnecessary open file handles.
- Ensures buffered data is properly flushed when closing normally.

## 10. with Statement

The `with` statement automatically closes the file after its block finishes, even if an exception occurs.

```python
with open("sample.txt", "r") as f:
    data = f.read()
    print(data)
```

Recommended approach: Use `with open()` instead of manually opening and closing files.

## 11. tell() Method

Returns the current position of the file pointer.

```python
with open("sample.txt", "r") as f:

    print(f.tell())

    f.read(5)

    print(f.tell())
```

## 12. seek() Method

Changes the position of the file pointer.

```python
with open("sample.txt", "r") as f:

    f.seek(0)

    print(f.read())
```

## 13. Binary File Handling

Binary mode is used to read and write files such as images, audio and PDFs.

```python
with open("image.jpg", "rb") as f:
    data = f.read()
```

Common binary modes:

- rb = Read Binary
- wb = Write Binary
- ab = Append Binary

## 14. File Operations Using os Module

Python provides the `os` module for working with files and directories.

```python
import os
```

| Method | Description |
|---|---|
| os.path.exists() | Checks whether a path exists |
| os.path.getsize() | Returns file size in bytes |
| os.rename() | Renames a file or directory |
| os.remove() | Deletes a file |
| os.mkdir() | Creates a directory |
| os.listdir() | Lists directory contents |
| os.rmdir() | Removes an empty directory |

Examples:

```python
import os

print(os.path.exists("sample.txt"))

print(os.listdir("."))

# os.rename("old.txt", "new.txt")
# os.remove("sample.txt")
# os.mkdir("myfolder")
```

---

# PART 2: ERROR HANDLING

## 15. What is Error Handling?

Error handling is the process of managing errors that occur during program execution.

It prevents unexpected program termination and allows us to handle problems properly.

### Types of Errors

1. Syntax Errors
2. Runtime Errors (Exceptions)
3. Logical Errors

### Syntax Error

Occurs when Python syntax rules are violated.

```python
# if True
#     print("Hello")
```

### Runtime Error

Occurs while the program is running.

```python
a = 10
b = 0

# print(a / b)
```

### Logical Error

The program executes but produces an incorrect result.

```python
a = 10
b = 20

ans = a - b

# If addition was intended, this is a logical error.
```

## 16. try and except

The `try` block contains code that might cause an exception.

The `except` block handles the exception.

```python
try:
    ans = 10 / 0

except:
    print("An Error Occurred")
```

## 17. Specific Exception Handling

Instead of using a general `except`, handle the expected exception.

```python
try:
    ans = 10 / 0

except ZeroDivisionError:
    print("Cannot Divide By Zero")
```

## 18. Multiple Except Blocks

We can handle different exceptions separately.

```python
try:
    num = int("abc")
    ans = 10 / num

except ValueError:
    print("Invalid Number")

except ZeroDivisionError:
    print("Cannot Divide By Zero")
```

## 19. Handling Multiple Exceptions Together

```python
try:
    num = int("abc")

except (ValueError, TypeError):
    print("Invalid Input")
```

## 20. else Block

The `else` block executes only when no exception occurs in the `try` block.

```python
try:
    ans = 10 / 2

except ZeroDivisionError:
    print("Cannot Divide By Zero")

else:
    print("Result:", ans)
```

## 21. finally Block

The `finally` block executes whether an exception occurs or not.

```python
try:
    ans = 10 / 2

except ZeroDivisionError:
    print("Error Occurred")

finally:
    print("Program Completed")
```

Useful for cleanup operations.

## 22. raise Keyword

The `raise` keyword is used to manually generate an exception.

```python
age = -5

if age < 0:
    raise ValueError("Age Cannot Be Negative")
```

## 23. Exception Object

We can access exception details using `as`.

```python
try:
    num = int("hello")

except ValueError as e:
    print("Error:", e)
```

## 24. Custom Exceptions

We can create our own exception classes by inheriting from `Exception`.

```python
class InvalidAgeError(Exception):
    pass


age = 15

if age < 18:
    raise InvalidAgeError("Age Must Be 18 Or Above")
```

Custom exceptions are useful when building applications with specific business rules.

---

# PART 3: IMPORTANT EXCEPTIONS

## 25. Common Python Exceptions

| Exception | Description |
|---|---|
| ZeroDivisionError | Division by zero |
| ValueError | Invalid value |
| TypeError | Invalid operation between types |
| IndexError | Invalid list or sequence index |
| KeyError | Dictionary key not found |
| NameError | Variable not defined |
| FileNotFoundError | File does not exist |
| PermissionError | Insufficient permission |
| ModuleNotFoundError | Module not found |
| ImportError | Import operation failed |
| AttributeError | Attribute does not exist |
| RuntimeError | General runtime problem |

---

# PART 4: FILE HANDLING WITH ERROR HANDLING

## 26. Handling FileNotFoundError

```python
try:
    with open("unknown.txt", "r") as f:
        print(f.read())

except FileNotFoundError:
    print("File Not Found")
```

## 27. Handling Multiple File Errors

```python
try:
    with open("sample.txt", "r") as f:
        print(f.read())

except FileNotFoundError:
    print("File Does Not Exist")

except PermissionError:
    print("Permission Denied")

except OSError as e:
    print("File Error:", e)
```

## 28. Why File Handling and Error Handling Are Important Together

Consider a real-world application:

A student management system needs to read student records from a file.

Possible problems:
- The file may not exist.
- The file may be empty.
- The program may not have permission.
- The file may contain invalid data.

Error handling allows the application to respond to these problems instead of crashing unexpectedly.

---

# PART 5: QUICK REVISION

## File Handling Methods

| Method | Purpose |
|---|---|
| open() | Opens a file |
| read() | Reads content |
| readline() | Reads one line |
| readlines() | Reads all lines into a list |
| write() | Writes content |
| writelines() | Writes multiple strings |
| close() | Closes a file |
| tell() | Returns current pointer position |
| seek() | Changes pointer position |

## Error Handling Keywords

| Keyword | Purpose |
|---|---|
| try | Contains risky code |
| except | Handles exceptions |
| else | Runs if no exception occurs |
| finally | Runs whether an exception occurs or not |
| raise | Manually raises an exception |
| as | Assigns an exception to a variable |

## Conclusion

File handling helps us store and retrieve data permanently.

Error handling helps us manage unexpected problems.

Both are important when developing real-world Python applications.
