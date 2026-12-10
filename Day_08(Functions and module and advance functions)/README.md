
# Python Functions, Modules and Advanced Functions

## 1. What is a Function?

A function is a reusable block of code that performs a specific task.

### Advantages
- Code reusability.
- Reduces code repetition.
- Makes code easier to understand.
- Makes debugging easier.

### Syntax

```python
def function_name():
    # statements

function_name()
```

## 2. Types of Functions

### A. Built-in Functions

Functions already provided by Python.

Examples:

```python
print("Hello")
len("Python")
max(10, 20, 30)
min(10, 20, 30)
sum([1, 2, 3])
type(10)
range(5)
```

### B. User-defined Functions

Functions created by programmers using `def`.

```python
def greet():
    print("Hello")

greet()
```

## 3. Parameters and Arguments

- Parameters are variables defined in a function.
- Arguments are actual values passed when calling a function.

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

Here:
- `a` and `b` are parameters.
- `10` and `20` are arguments.

## 4. Types of Arguments

| Type | Description |
|---|---|
| Positional | Values passed according to position |
| Keyword | Values passed using parameter names |
| Default | Uses a default value if no argument is provided |
| Variable-length | Accepts multiple arguments using `*args` and `**kwargs` |

### A. Positional Arguments

```python
def display(name, age):
    print(name, age)

display("Ravi", 21)
```

### B. Keyword Arguments

```python
def display(name, age):
    print(name, age)

display(age=21, name="Ravi")
```

### C. Default Arguments

```python
def greet(name="User"):
    print("Hello", name)

greet()
greet("Ravi")
```

### D. Variable-length Arguments (*args)

Used to accept any number of positional arguments.

```python
def add(*args):
    print(args)

add(10, 20, 30, 40)
```

`args` is stored as a tuple.

### E. Keyword Variable-length Arguments (**kwargs)

Used to accept any number of keyword arguments.

```python
def details(**kwargs):
    print(kwargs)

details(name="Ravi", age=21)
```

`kwargs` is stored as a dictionary.

## 5. Return Statement

The `return` statement sends a result back from a function.

```python
def add(a, b):
    return a + b

ans = add(10, 20)
print(ans)
```

### Print vs Return

| print() | return |
|---|---|
| Displays output | Sends value back |
| Does not return the displayed value | Can be stored in a variable |
| Mainly used for displaying | Used for calculations and further operations |

## 6. Returning Multiple Values

Python allows a function to return multiple values.

```python
def calculate(a, b):
    return a + b, a - b

sum1, diff = calculate(10, 5)
```

Python packs these returned values into a tuple.

---

# PART 2: VARIABLE SCOPE

## 7. Local Variables

A variable created inside a function is called a local variable.

```python
def display():
    x = 10
    print(x)

display()
```

It is normally accessible only inside that function.

## 8. Global Variables

A variable created outside a function is called a global variable.

```python
x = 100

def display():
    print(x)

display()
```

It can be accessed inside functions.

## 9. Global Keyword

Used to modify a global variable inside a function.

```python
x = 10

def change():
    global x
    x = 20

change()
print(x)
```

Output: `20`

## 10. Nonlocal Keyword

Used in nested functions to modify a variable from the nearest enclosing function.

```python
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20

    inner()
    print(x)

outer()
```

Output: `20`

---

# PART 3: ADVANCED FUNCTIONS

## 11. Lambda Functions

A lambda function is a small anonymous function.

It is generally used for short operations.

### Syntax

```python
lambda arguments: expression
```

Example:

```python
square = lambda x: x * x

print(square(5))
```

Output: `25`

## 12. map() Function

Applies a function to every element of an iterable.

```python
nums = [1, 2, 3, 4]

ans = list(map(lambda x: x * 2, nums))

print(ans)
```

Output: `[2, 4, 6, 8]`

## 13. filter() Function

Filters elements based on a condition.

```python
nums = [1, 2, 3, 4, 5, 6]

ans = list(filter(lambda x: x % 2 == 0, nums))

print(ans)
```

Output: `[2, 4, 6]`

## 14. reduce() Function

Reduces an iterable into a single value by repeatedly applying a function.

It is available in the `functools` module.

```python
from functools import reduce

nums = [1, 2, 3, 4]

ans = reduce(lambda a, b: a + b, nums)

print(ans)
```

Output: `10`

### Difference Between map(), filter() and reduce()

| Function | Purpose |
|---|---|
| map() | Transforms every element |
| filter() | Selects elements based on a condition |
| reduce() | Combines elements into one result |

## 15. Nested Functions

A function defined inside another function.

```python
def outer():
    def inner():
        print("Inner Function")

    inner()

outer()
```

## 16. First-Class Functions

In Python, functions are first-class objects.

This means functions can be:
- Stored in variables.
- Passed as arguments.
- Returned from other functions.

### Function as a Variable

```python
def greet():
    print("Hello")

temp = greet
temp()
```

### Function as an Argument

```python
def square(x):
    return x * x

def calculate(func, n):
    return func(n)

print(calculate(square, 5))
```

### Function Returning Another Function

```python
def outer():
    def inner():
        return "Hello"

    return inner

ans = outer()
print(ans())
```

## 17. Closures

A closure is an inner function that remembers variables from its enclosing function even after the outer function has finished executing.

```python
def outer(x):

    def inner(y):
        return x + y

    return inner

add = outer(10)

print(add(5))
```

Output: `15`

## 18. Recursion

A function calling itself is called recursion.

Every recursive function should have a base condition to stop recursion.

Example: Factorial

```python
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)

print(factorial(5))
```

Output: `120`

## 19. Decorators

A decorator modifies or extends the behavior of another function without directly changing its original code.

```python
def decorator(func):

    def wrapper():
        print("Before Function")

        func()

        print("After Function")

    return wrapper


@decorator
def greet():
    print("Hello")

greet()
```

Output:

```text
Before Function
Hello
After Function
```

## 20. Generators

Generators produce values one at a time using the `yield` keyword.

They are useful for memory-efficient iteration.

```python
def numbers():
    yield 1
    yield 2
    yield 3

for i in numbers():
    print(i)
```

### Difference Between return and yield

| return | yield |
|---|---|
| Returns a value and exits the function | Produces a value and pauses the function |
| Does not resume the same function call | Can resume from where it paused |
| Commonly used in normal functions | Used in generator functions |

## 21. Function Annotations

Annotations provide information about expected parameter and return types.

```python
def add(a: int, b: int) -> int:
    return a + b
```

Note: Python does not automatically enforce these types.

---

# PART 4: MODULES

## 22. What is a Module?

A module is a Python file containing functions, variables and classes that can be reused in another Python file.

Example:

```text
project/
    main.py
    mymodule.py
```

### mymodule.py

```python
def greet(name):
    return "Hello " + name
```

### main.py

```python
import mymodule

print(mymodule.greet("Ravi"))
```

## 23. Types of Modules

### A. Built-in Modules

Modules already available in Python.

Examples:

- math
- random
- os
- sys
- datetime
- statistics

### B. User-defined Modules

Modules created by programmers.

Example: `mymodule.py`

### C. External Modules

Modules installed separately using pip.

Examples:

- numpy
- pandas
- requests

Installation:

```bash
pip install numpy
```

## 24. Different Ways to Import Modules

### A. Import Entire Module

```python
import math

print(math.sqrt(25))
```

### B. Import Specific Functions

```python
from math import sqrt, factorial

print(sqrt(25))
```

### C. Import Using Alias

```python
import math as m

print(m.pi)
```

### D. Import Everything

```python
from math import *
```

This imports all public names from a module. Avoid it in larger programs because names can conflict.

## 25. Useful Module Functions

| Function | Description |
|---|---|
| dir() | Lists names available in a module or object |
| help() | Displays documentation |
| type() | Returns the type of an object |

Example:

```python
import math

print(dir(math))
help(math.sqrt)
```

## 26. Packages

A package is a way to organize related Python modules into directories.

Example:

```text
project/
    main.py
    mypackage/
        __init__.py
        addition.py
        subtraction.py
```

### addition.py

```python
def add(a, b):
    return a + b
```

### main.py

```python
from mypackage.addition import add

print(add(10, 20))
```

---

# PART 5: MAIN FUNCTION

## 27. if __name__ == "__main__"

This condition checks whether a Python file is being executed directly or imported as a module.

```python
def main():
    print("Program Started")

if __name__ == "__main__":
    main()
```

- If the file runs directly, `__name__` is `"__main__"`.
- If the file is imported, `__name__` is the module name.

This prevents certain code from executing automatically when a module is imported.

---

# PART 6: IMPORTANT SUMMARY

## Function Concepts

| Concept | Purpose |
|---|---|
| def | Creates a function |
| return | Returns a result |
| *args | Accepts multiple positional arguments |
| **kwargs | Accepts multiple keyword arguments |
| lambda | Creates an anonymous function |
| map() | Transforms elements |
| filter() | Filters elements |
| reduce() | Combines elements |
| recursion | Function calls itself |
| decorator | Extends function behavior |
| generator | Produces values using yield |
| closure | Remembers enclosing variables |

## Module Concepts

| Concept | Purpose |
|---|---|
| import | Imports a module |
| from | Imports specific names |
| as | Creates an alias |
| dir() | Lists available names |
| help() | Shows documentation |
| Package | Organizes related modules |

## Conclusion

Functions help us write reusable code.

Advanced functions help us write flexible and efficient programs.

Modules and packages help us organize code and reuse functionality across multiple Python files.
