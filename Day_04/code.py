
# ==========================================
# 1. CREATING A LIST
# ==========================================

# Creating a list
arr = [10, 20, 30, 40, 50]

print("List:", arr)

# List with different data types
data = [10, "Python", 20.5, True]

print("Different Data Types:", data)

# Empty list
temp = []

print("Empty List:", temp)


# ==========================================
# 2. ACCESSING LIST ELEMENTS
# ==========================================

arr = [10, 20, 30, 40, 50]

# Accessing elements using index
print("First Element:", arr[0])
print("Second Element:", arr[1])
print("Last Element:", arr[-1])

# Accessing elements using slicing
print("First Three Elements:", arr[0:3])
print("From Second Element:", arr[1:])
print("Complete List:", arr[:])


# ==========================================
# 3. UPDATING LIST ELEMENTS
# ==========================================

arr = [10, 20, 30, 40, 50]

# Updating an element
arr[1] = 100

print("Updated List:", arr)


# ==========================================
# 4. BASIC LIST METHODS
# ==========================================

arr = [10, 20, 30]

# append() - Adds an element at the end
arr.append(40)
print("After Append:", arr)

# insert() - Adds an element at a specific index
arr.insert(1, 15)
print("After Insert:", arr)

# extend() - Adds multiple elements
arr.extend([50, 60])
print("After Extend:", arr)

# remove() - Removes the specified element
arr.remove(15)
print("After Remove:", arr)

# pop() - Removes an element using index
arr.pop(2)
print("After Pop:", arr)

# index() - Returns the index of an element
print("Index of 40:", arr.index(40))

# count() - Counts occurrences of an element
arr.append(40)
print("Count of 40:", arr.count(40))

# sort() - Sorts the list in ascending order
arr.sort()
print("After Sort:", arr)

# reverse() - Reverses the list
arr.reverse()
print("After Reverse:", arr)

# copy() - Creates a copy of the list
new_arr = arr.copy()
print("Copied List:", new_arr)

# clear() - Removes all elements
new_arr.clear()
print("After Clear:", new_arr)


# ==========================================
# 5. ITERATING THROUGH A LIST
# ==========================================

arr = [10, 20, 30, 40, 50]

# Using for loop
print("\nUsing For Loop")

for i in arr:
    print(i)

# Using index
print("\nUsing Index")

for i in range(len(arr)):
    print(arr[i])


# ==========================================
# 6. CHECKING ELEMENTS IN A LIST
# ==========================================

arr = [10, 20, 30, 40, 50]

# Checking whether an element exists
if 30 in arr:
    print("Element Found")
else:
    print("Element Not Found")


# ==========================================
# 7. BASIC LIST OPERATIONS
# ==========================================

arr = [10, 20, 30, 40, 50]

# Length of list
print("Length:", len(arr))

# Minimum element
print("Minimum:", min(arr))

# Maximum element
print("Maximum:", max(arr))

# Sum of elements
print("Sum:", sum(arr))

# Concatenation
a = [1, 2, 3]
b = [4, 5, 6]

c = a + b

print("Concatenated List:", c)

# Repetition
print("Repeated List:", a * 2)


# ==========================================
# 8. NESTED LIST
# ==========================================

arr = [
    [10, 20],
    [30, 40],
    [50, 60]
]

# Accessing nested list elements
print("First Row:", arr[0])
print("Element:", arr[1][0])


# ==========================================
# 9. SMALL PRACTICE EXAMPLES
# ==========================================

# Find the sum of all elements

arr = [10, 20, 30, 40, 50]

ans = 0

for i in arr:
    ans += i

print("Sum of Elements:", ans)


# Find the largest element

arr = [10, 50, 20, 80, 30]

ans = arr[0]

for i in arr:
    if i > ans:
        ans = i

print("Largest Element:", ans)


# Count even numbers

arr = [10, 15, 20, 25, 30, 35]

count = 0

for i in arr:
    if i % 2 == 0:
        count += 1

print("Even Numbers Count:", count)
