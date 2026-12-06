# Python Basics – Comments, Variables, Data Types & Type Conversion

## 1. Comments in Python

Comments are statements written in a program to explain the code. They are ignored during program execution.

Comments improve code readability and help developers understand the purpose of the code.

### Types of Comments

**Single-line Comments**

We use `#` to write single-line comments.

```python
# This is a single-line comment
print("Hello Python")
```

**Multi-line Comments**

Python does not have a special syntax for multi-line comments. We can use multiple `#` symbols.

```python
# This is line 1
# This is line 2
# This is line 3
```

We can also use triple quotes for documentation strings (docstrings).

```python
"""
This is a multi-line
string example.
"""
```

## 2. Variables in Python

A variable is a name used to store or refer to a value.

Python does not require us to declare the data type explicitly. It automatically identifies the type based on the assigned value.

### Syntax

```python
variable_name = value
```

### Example

```python
name = "Python"
age = 25
salary = 25000.50

print(name)
print(age)
print(salary)
```

### Rules for Naming Variables

1. Variable names can contain letters, numbers, and underscores.
2. Variable names cannot start with a number.
3. Spaces are not allowed.
4. Python keywords cannot be used as variable names.
5. Variable names are case-sensitive.

### Dynamic Typing

Python supports dynamic typing, which means the same variable can hold different types of values at different times.

```python
a = 10
print(type(a))

a = "Hello"
print(type(a))
```

Output:

```text
<class 'int'>
<class 'str'>
```

## 3. Data Types in Python

A data type specifies the type of value stored in a variable.

Python provides the following built-in data types.

### 1. Numeric Data Types

Used to store numerical values.

| Data Type | Description | Example |
|---|---|---|
| int | Whole numbers | `10`, `-5` |
| float | Decimal numbers | `10.5`, `3.14` |
| complex | Complex numbers | `2+3j` |

```python
a = 10
b = 10.5
c = 2 + 3j

print(type(a))
print(type(b))
print(type(c))
```

### 2. String (str)

A string is a collection of characters enclosed within single quotes, double quotes, or triple quotes.

```python
name = "Python"
college = 'Aditya University'

print(name)
print(type(name))
```

### 3. Boolean (bool)

Boolean represents only two values: `True` and `False`.

```python
a = True
b = False

print(type(a))
```


### 4. None Type

`None` represents the absence of a value.

```python
a = None

print(type(a))
```

### Checking Data Types

We use the built-in `type()` function to identify the data type of a variable.

```python
a = 100
b = "Hello"
c = 10.5

print(type(a))
print(type(b))
print(type(c))
```

## 4. Type Conversion in Python

Type conversion means converting one data type into another data type.

Python supports two types of type conversion.

### 1. Implicit Type Conversion

Python automatically converts one data type into another without requiring the programmer to perform the conversion manually.

**Example:**

```python
a = 10
b = 2.5

c = a + b

print(c)
print(type(c))
```

Output:

```text
12.5
<class 'float'>
```

Here, Python automatically converts the integer into a float during the operation.

### 2. Explicit Type Conversion (Type Casting)

Explicit conversion means manually converting one data type into another using built-in functions.

| Function | Conversion |
|---|---|
| `int()` | Converts to integer |
| `float()` | Converts to float |
| `str()` | Converts to string |
| `bool()` | Converts to boolean |
| `list()` | Converts to list |
| `tuple()` | Converts to tuple |
| `set()` | Converts to set |
| `dict()` | Converts suitable key-value pairs to dictionary |

**Example 1: String to Integer**

```python
a = "100"
b = int(a)

print(b)
print(type(b))
```

Output:

```text
100
<class 'int'>
```

**Example 2: Integer to Float**

```python
a = 10
b = float(a)

print(b)
```

Output:

```text
10.0
```

**Example 3: Integer to String**

```python
a = 100
b = str(a)

print(b)
print(type(b))
```

Output:

```text
100
<class 'str'>
```

### Important Note

Not every conversion is possible.

```python
a = "Hello"
b = int(a)
```

This produces a `ValueError` because `"Hello"` cannot be converted into an integer.

## 5. Summary

| Concept | Meaning |
|---|---|
| Comments | Explain the code |
| Variables | Names used to refer to values |
| Data Types | Specify the type of value |
| Dynamic Typing | Variables can refer to different data types |
| Implicit Conversion | Automatic type conversion |
| Explicit Conversion | Manual type conversion using functions |

## 6. Conclusion

Comments make code understandable, variables help store and manage values, data types define the kind of values we work with, and type conversion allows us to convert values between different data types.

These are the fundamental concepts required to understand Python programming.
