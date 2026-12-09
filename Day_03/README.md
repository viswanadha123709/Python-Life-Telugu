
# Python Basics - Operators, Conditions and Loops

## Introduction

Python is a high-level, interpreted, general-purpose programming language.

Python is known for its simple syntax and readability.
It is widely used in Web Development, Data Science,
Artificial Intelligence, Machine Learning and Automation.

This repository covers three important fundamental concepts
of Python programming:

1. Operators
2. Conditional Statements
3. Looping Statements

---

## 1. Operators in Python

Operators are special symbols used to perform operations
on variables and values.

### Types of Operators

| Operator Type | Description | Example |
|---|---|---|
| Arithmetic | Performs mathematical operations | a + b |
| Comparison | Compares two values | a > b |
| Logical | Combines conditions | a and b |
| Assignment | Assigns values to variables | a += 5 |
| Membership | Checks whether a value exists | 10 in arr |
| Identity | Checks object identity | a is b |
| Bitwise | Performs bit-level operations | a & b |

### Arithmetic Operators

- `+` Addition
- `-` Subtraction
- `*` Multiplication
- `/` Division
- `//` Floor Division
- `%` Modulus
- `**` Exponentiation

### Comparison Operators

- `==` Equal to
- `!=` Not equal to
- `>` Greater than
- `<` Less than
- `>=` Greater than or equal to
- `<=` Less than or equal to

### Logical Operators

- `and` - Returns True when both conditions are True.
- `or` - Returns True when at least one condition is True.
- `not` - Reverses the result.

---

## 2. Conditional Statements

Conditional statements are used to execute different
blocks of code based on specific conditions.

### Types of Conditional Statements

**1. if statement**

Executes a block when the condition is True.

**2. if-else statement**

Executes one block if the condition is True
and another block if it is False.

**3. if-elif-else statement**

Checks multiple conditions one by one.

**4. Nested if statement**

An if statement inside another if statement.

### Example

```python
num = 10

if num > 0:
    print("Positive")
else:
    print("Negative or Zero")
```

---

## 3. Looping Statements

Loops are used to execute a block of code repeatedly.

### Types of Loops

**1. For Loop**

Used to iterate over a sequence or range of values.

```python
for i in range(1, 6):
    print(i)
```

**2. While Loop**

Executes repeatedly as long as the condition is True.

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

### Loop Control Statements

| Statement | Description |
|---|---|
| break | Terminates the loop |
| continue | Skips the current iteration |
| pass | Does nothing; acts as a placeholder |

### Nested Loops

A loop inside another loop is called a nested loop.

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
```

---

## 4. What I Learned

- Different types of Python operators.
- Performing arithmetic and logical operations.
- Using if, if-else and if-elif-else.
- Understanding nested conditional statements.
- Using for and while loops.
- Understanding break, continue and pass.
- Implementing nested loops.
- Solving basic programming problems.

---

## 5. Practice Problems

1. Check whether a number is positive, negative or zero.
2. Check whether a number is even or odd.
3. Find the largest of three numbers.
4. Print numbers from 1 to 100.
5. Print the multiplication table of a number.
6. Find the sum of the first N natural numbers.
7. Find the factorial of a number.
8. Print all even numbers between 1 and 100.
9. Reverse a number using a while loop.
10. Check whether a number is prime.

---

## Conclusion

Operators, conditional statements and loops are
the fundamental building blocks of Python programming.

Understanding these concepts helps in developing
problem-solving skills and writing efficient programs.

Happy Coding! 🚀
