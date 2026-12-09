
# ==========================================
# 1. OPERATORS IN PYTHON
# ==========================================

a = 10
b = 3

# Arithmetic Operators
print("Arithmetic Operators")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)

# Comparison Operators
print("\nComparison Operators")
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# Logical Operators
print("\nLogical Operators")
print(a > 5 and b < 5)
print(a > 5 or b > 5)
print(not(a > 5))

# Assignment Operators
print("\nAssignment Operators")
x = 10
x += 5
print("After += :", x)

x -= 3
print("After -= :", x)

x *= 2
print("After *= :", x)

# Membership Operators
print("\nMembership Operators")
arr = [10, 20, 30, 40]
print(20 in arr)
print(50 not in arr)

# Identity Operators
print("\nIdentity Operators")
x = [1, 2, 3]
y = x
z = [1, 2, 3]

print(x is y)
print(x is z)


# ==========================================
# 2. CONDITIONAL STATEMENTS
# ==========================================

# Simple if statement
age = 20

if age >= 18:
    print("\nEligible to vote")


# if-else statement
num = 7

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# if-elif-else statement
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


# Nested if statement
age = 22
has_id = True

if age >= 18:
    if has_id:
        print("Entry Allowed")
    else:
        print("ID Required")
else:
    print("Entry Not Allowed")


# ==========================================
# 3. LOOPING STATEMENTS
# ==========================================

# For Loop
print("\nFor Loop")

for i in range(1, 6):
    print(i)


# While Loop
print("\nWhile Loop")

i = 1

while i <= 5:
    print(i)
    i += 1


# Break Statement
print("\nBreak Statement")

for i in range(1, 10):
    if i == 5:
        break
    print(i)


# Continue Statement
print("\nContinue Statement")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# Pass Statement
print("\nPass Statement")

for i in range(1, 6):
    if i == 3:
        pass
    print(i)


# Nested Loops
print("\nNested Loops")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# ==========================================
# 4. SMALL PRACTICE EXAMPLE
# ==========================================

# Print multiplication table

num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Sum of first N natural numbers

n = 10
ans = 0

for i in range(1, n + 1):
    ans += i

print("Sum:", ans)
