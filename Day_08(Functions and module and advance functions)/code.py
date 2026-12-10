
# ==========================================
# PYTHON FUNCTIONS, MODULES AND ADVANCED FUNCTIONS
# ==========================================


# ==========================================
# PART 1: FUNCTIONS
# ==========================================

# 1. Basic Function

def greet():
    print("Hello Python!")

greet()


# 2. Function with Parameters

def add(a, b):
    print("Sum:", a + b)

add(10, 20)


# 3. Function with Return

def multiply(a, b):
    return a * b

ans = multiply(5, 4)
print("Multiplication:", ans)


# 4. Default Arguments

def welcome(name="User"):
    print("Welcome", name)

welcome()
welcome("Ravi")


# 5. Keyword Arguments

def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(age=21, name="Ravi")


# 6. Positional Arguments

def display(name, city):
    print(name, city)

display("Ravi", "Hyderabad")


# 7. Variable-Length Arguments (*args)

def total(*args):
    ans = 0

    for i in args:
        ans += i

    print("Total:", ans)

total(10, 20)
total(10, 20, 30, 40)


# 8. Keyword Variable-Length Arguments (**kwargs)

def details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

details(name="Ravi", age=21, city="Hyderabad")


# 9. Function Returning Multiple Values

def calculate(a, b):
    return a + b, a - b, a * b

sum1, diff, mul = calculate(10, 5)

print(sum1)
print(diff)
print(mul)


# ==========================================
# PART 2: VARIABLE SCOPE
# ==========================================

# 10. Local Variable

def local_example():
    x = 10
    print("Local:", x)

local_example()


# 11. Global Variable

x = 100

def global_example():
    print("Global:", x)

global_example()


# 12. Global Keyword

count = 0

def increase():
    global count
    count += 1

increase()
print("Count:", count)


# 13. Nonlocal Keyword

def outer():
    x = 10

    def inner():
        nonlocal x
        x += 5

    inner()
    print("Nonlocal:", x)

outer()


# ==========================================
# PART 3: ADVANCED FUNCTIONS
# ==========================================

# 14. Lambda Function

square = lambda x: x * x

print("Square:", square(5))


# 15. map() Function

nums = [1, 2, 3, 4, 5]

ans = list(map(lambda x: x * 2, nums))

print("Map:", ans)


# 16. filter() Function

ans = list(filter(lambda x: x % 2 == 0, nums))

print("Filter:", ans)


# 17. reduce() Function

from functools import reduce

ans = reduce(lambda a, b: a + b, nums)

print("Reduce:", ans)


# 18. Nested Functions

def outer_function():

    def inner_function():
        print("Inside Inner Function")

    inner_function()

outer_function()


# 19. Function as an Argument

def square_num(x):
    return x * x

def calculate_num(func, n):
    return func(n)

print("Function as Argument:", calculate_num(square_num, 5))


# 20. Function Returning Another Function

def outer_function():
    def inner_function():
        return "Hello from Inner Function"

    return inner_function

ans = outer_function()
print(ans())


# 21. Recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print("Factorial:", factorial(5))


# 22. Decorators

def my_decorator(func):

    def wrapper():
        print("Before Function")

        func()

        print("After Function")

    return wrapper


@my_decorator
def say_hello():
    print("Hello!")

say_hello()


# 23. Generator Function

def generate_numbers():
    yield 1
    yield 2
    yield 3

for i in generate_numbers():
    print("Generator:", i)


# 24. Function Annotations

def add_numbers(a: int, b: int) -> int:
    return a + b

print("Annotations:", add_numbers(10, 20))


# ==========================================
# PART 4: MODULES
# ==========================================

# 25. Importing a Module

import math

print("Square Root:", math.sqrt(25))
print("Power:", math.pow(2, 3))
print("Factorial:", math.factorial(5))


# 26. Importing Specific Functions

from math import sqrt, factorial

print(sqrt(36))
print(factorial(4))


# 27. Importing with Alias

import math as m

print(m.pi)


# 28. Creating Your Own Module
# Create another Python file named mymodule.py
# Add this code inside that file:
#
# def greet(name):
#     return "Hello " + name
#
# Then import it in this file:

# import mymodule
# print(mymodule.greet("Ravi"))


# 29. dir() Function

print("Math Module Functions:", dir(math))


# 30. help() Function

help(math.sqrt)


# ==========================================
# PART 5: MAIN FUNCTION
# ==========================================

def main():
    print("Program Started")

if __name__ == "__main__":
    main()
