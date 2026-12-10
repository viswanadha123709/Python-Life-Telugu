
# ==========================================
# Python Sets and Set Methods
# ==========================================

# 1. Creating a Set
s = {10, 20, 30, 40, 50}
print("Set:", s)

# Empty Set
s1 = set()
print("Empty Set:", s1)

# Duplicate values are automatically removed
s2 = {10, 20, 20, 30, 30, 40}
print("Without Duplicates:", s2)


# 2. Accessing Set Elements
# Sets are unordered, so we cannot access elements using indexes.

for i in s:
    print(i)


# 3. Adding Elements
s.add(60)
print("After add():", s)


# 4. Updating Multiple Elements
s.update([70, 80, 90])
print("After update():", s)


# 5. Removing Elements

# remove() - Gives KeyError if element is not present
s.remove(10)
print("After remove():", s)

# discard() - Does not give an error if element is absent
s.discard(100)
print("After discard():", s)

# pop() - Removes and returns an arbitrary element
temp = s.pop()
print("Popped Element:", temp)
print("After pop():", s)


# 6. Clearing the Set
s3 = {1, 2, 3}
s3.clear()
print("After clear():", s3)


# 7. Set Operations

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Union - Combines both sets
print("Union:", a.union(b))
print("Union using |:", a | b)

# Intersection - Common elements
print("Intersection:", a.intersection(b))
print("Intersection using &:", a & b)

# Difference - Elements present in a but not in b
print("Difference:", a.difference(b))
print("Difference using -:", a - b)

# Symmetric Difference - Elements not common to both
print("Symmetric Difference:", a.symmetric_difference(b))
print("Using ^:", a ^ b)


# 8. Updating Set Operations

a = {1, 2, 3}
b = {3, 4, 5}

a.update(b)
print("After union update:", a)

a = {1, 2, 3}
a.intersection_update(b)
print("After intersection update:", a)

a = {1, 2, 3}
a.difference_update(b)
print("After difference update:", a)

a = {1, 2, 3}
a.symmetric_difference_update(b)
print("After symmetric difference update:", a)


# 9. Checking Relationships

x = {1, 2}
y = {1, 2, 3, 4}
z = {5, 6}

# issubset()
print("Subset:", x.issubset(y))

# issuperset()
print("Superset:", y.issuperset(x))

# isdisjoint() - True if no common elements
print("Disjoint:", x.isdisjoint(z))


# 10. Copying a Set
original = {10, 20, 30}
copied = original.copy()

print("Original:", original)
print("Copied:", copied)


# 11. Membership Operators
nums = {10, 20, 30}

print(20 in nums)
print(50 not in nums)


# 12. Frozen Set
# Immutable version of a set
fs = frozenset([1, 2, 3, 4])

print("Frozen Set:", fs)

# fs.add(5)  # AttributeError: frozenset cannot be modified
