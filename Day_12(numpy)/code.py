
import numpy as np

# 1. Creating Arrays
arr = np.array([10, 20, 30, 40, 50])
print("Original Array:", arr)

# 2. Array Properties
print("\nArray Dimension:", arr.ndim)
print("Array Shape:", arr.shape)
print("Array Size:", arr.size)
print("Data Type:", arr.dtype)

# 3. Creating Different Arrays
zeros = np.zeros(5)
ones = np.ones(5)
full = np.full(5, 7)
range_arr = np.arange(1, 11)

print("\nZeros:", zeros)
print("Ones:", ones)
print("Full:", full)
print("Range:", range_arr)

# 4. Array Indexing and Slicing
print("\nFirst Element:", arr[0])
print("Last Element:", arr[-1])
print("Slicing:", arr[1:4])

# 5. Mathematical Operations
print("\nAddition:", arr + 5)
print("Subtraction:", arr - 5)
print("Multiplication:", arr * 2)
print("Division:", arr / 2)
print("Power:", arr ** 2)

# 6. Statistical Operations
print("\nSum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Standard Deviation:", np.std(arr))

# 7. Two-Dimensional Arrays
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\nMatrix:\n", matrix)
print("Matrix Shape:", matrix.shape)
print("First Row:", matrix[0])
print("First Column:", matrix[:, 0])

# 8. Reshaping Arrays
new_arr = np.arange(1, 10)
reshaped = new_arr.reshape(3, 3)

print("\nReshaped Array:\n", reshaped)

# 9. Matrix Operations
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print("\nMatrix Addition:\n", a + b)
print("Matrix Multiplication:\n", np.dot(a, b))
print("Transpose:\n", a.T)

# 10. Filtering Arrays
numbers = np.array([10, 25, 30, 45, 50, 65])

print("\nNumbers greater than 30:", numbers[numbers > 30])

# 11. Sorting
unsorted = np.array([50, 10, 40, 20, 30])
print("\nSorted Array:", np.sort(unsorted))

# 12. Random Numbers
random_arr = np.random.randint(1, 100, 5)
print("\nRandom Array:", random_arr)
