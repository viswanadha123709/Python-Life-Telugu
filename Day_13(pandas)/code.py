
import pandas as pd
import numpy as np

# 1. Creating a Series
data = [10, 20, 30, 40, 50]

s = pd.Series(data)

print("Series:")
print(s)

# 2. Creating a DataFrame
data = {
    "Name": ["Ram", "Sam", "John", "David", "Alex"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [85, 90, 78, 95, 88],
    "City": ["Hyderabad", "Chennai", "Delhi", "Mumbai", "Pune"]
}

df = pd.DataFrame(data)

print("\nDataFrame:")
print(df)

# 3. Viewing Data
print("\nFirst 3 Rows:")
print(df.head(3))

print("\nLast 2 Rows:")
print(df.tail(2))

print("\nDataFrame Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())

# 4. DataFrame Properties
print("\nShape:", df.shape)
print("Columns:", df.columns)
print("Index:", df.index)
print("Data Types:\n", df.dtypes)
print("Total Elements:", df.size)

# 5. Selecting Columns
print("\nNames:")
print(df["Name"])

print("\nName and Marks:")
print(df[["Name", "Marks"]])

# 6. Selecting Rows using iloc and loc
print("\nFirst Row using iloc:")
print(df.iloc[0])

print("\nSecond Row using loc:")
print(df.loc[1])

print("\nFirst 3 Rows and 2 Columns:")
print(df.iloc[0:3, 0:2])

# 7. Filtering Data
print("\nStudents with Marks > 85:")
print(df[df["Marks"] > 85])

print("\nStudents with Age >= 21:")
print(df[df["Age"] >= 21])

# 8. Adding a New Column
df["Grade"] = ["B", "A", "C", "A+", "B"]

print("\nAfter Adding Grade:")
print(df)

# 9. Updating Values
df.loc[0, "Marks"] = 92

print("\nAfter Updating Marks:")
print(df)

# 10. Adding a New Row
new_row = pd.DataFrame({
    "Name": ["Peter"],
    "Age": [24],
    "Marks": [89],
    "City": ["Bangalore"],
    "Grade": ["A"]
})

df = pd.concat([df, new_row], ignore_index=True)

print("\nAfter Adding Row:")
print(df)

# 11. Removing Columns
df = df.drop("Grade", axis=1)

print("\nAfter Removing Grade Column:")
print(df)

# 12. Sorting Data
df = df.sort_values(by="Marks", ascending=False)

print("\nSorted by Marks:")
print(df)

# 13. Handling Missing Values
data = {
    "Name": ["Ram", "Sam", "John", "David"],
    "Marks": [85, np.nan, 78, np.nan],
    "Age": [21, 22, np.nan, 23]
}

df2 = pd.DataFrame(data)

print("\nData with Missing Values:")
print(df2)

print("\nMissing Value Count:")
print(df2.isnull().sum())

# Filling Missing Values
df2["Marks"] = df2["Marks"].fillna(df2["Marks"].mean())
df2["Age"] = df2["Age"].fillna(df2["Age"].mean())

print("\nAfter Filling Missing Values:")
print(df2)

# 14. Removing Duplicate Rows
data = {
    "Name": ["Ram", "Sam", "Ram", "John"],
    "Marks": [85, 90, 85, 78]
}

df3 = pd.DataFrame(data)

print("\nBefore Removing Duplicates:")
print(df3)

df3 = df3.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df3)

# 15. GroupBy Operations
data = {
    "Department": ["IT", "HR", "IT", "HR", "Sales"],
    "Salary": [50000, 30000, 60000, 35000, 40000]
}

df4 = pd.DataFrame(data)

print("\nAverage Salary by Department:")
print(df4.groupby("Department")["Salary"].mean())

print("\nTotal Salary by Department:")
print(df4.groupby("Department")["Salary"].sum())

# 16. CSV Operations

# Save DataFrame into CSV
df.to_csv("students.csv", index=False)

# Read CSV File
new_df = pd.read_csv("students.csv")

print("\nData Read from CSV:")
print(new_df)

# 17. Random Sampling
print("\nRandom 2 Rows:")
print(df.sample(2))

# 18. Value Counts
print("\nCity Counts:")
print(df["City"].value_counts())

# 19. Applying Functions
df["Marks_Doubled"] = df["Marks"].apply(lambda x: x * 2)

print("\nAfter Applying Function:")
print(df)
