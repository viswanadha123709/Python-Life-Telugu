
import matplotlib.pyplot as plt
import numpy as np

# 1. Simple Line Plot
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.plot(x, y)
plt.title("Simple Line Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.show()


# 2. Line Plot with Different Styles
x = [1, 2, 3, 4, 5]
y1 = [10, 20, 30, 40, 50]
y2 = [5, 15, 25, 35, 45]

plt.plot(x, y1, color="blue", marker="o", label="Line 1")
plt.plot(x, y2, color="red", linestyle="--", marker="s", label="Line 2")

plt.title("Multiple Line Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.legend()
plt.grid()
plt.show()


# 3. Bar Chart
names = ["Ram", "Sam", "John", "David"]
marks = [85, 90, 78, 95]

plt.bar(names, marks, color="skyblue")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()


# 4. Horizontal Bar Chart
plt.barh(names, marks, color="orange")
plt.title("Horizontal Bar Chart")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()


# 5. Scatter Plot
x = [10, 20, 30, 40, 50]
y = [15, 25, 20, 45, 40]

plt.scatter(x, y, color="green", marker="o")
plt.title("Scatter Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.show()


# 6. Histogram
data = [10, 20, 20, 30, 30, 30, 40, 40, 50, 50, 60]

plt.hist(data, bins=5, color="purple", edgecolor="black")
plt.title("Histogram")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.show()


# 7. Pie Chart
subjects = ["Python", "Java", "C++", "SQL"]
values = [40, 25, 20, 15]

plt.pie(
    values,
    labels=subjects,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Subject Distribution")
plt.show()


# 8. Box Plot
data = [10, 20, 25, 30, 35, 40, 45, 50, 100]

plt.boxplot(data)
plt.title("Box Plot")
plt.ylabel("Values")
plt.show()


# 9. Subplots
x = np.arange(1, 6)
y = x ** 2

fig, ax = plt.subplots(2, 2, figsize=(10, 8))

ax[0, 0].plot(x, y)
ax[0, 0].set_title("Line Plot")

ax[0, 1].bar(x, y)
ax[0, 1].set_title("Bar Chart")

ax[1, 0].scatter(x, y)
ax[1, 0].set_title("Scatter Plot")

ax[1, 1].hist(y, bins=5)
ax[1, 1].set_title("Histogram")

plt.tight_layout()
plt.show()


# 10. Plotting Mathematical Functions
x = np.linspace(-10, 10, 100)

y1 = x ** 2
y2 = np.sin(x)
y3 = np.cos(x)

plt.plot(x, y1, label="x squared")
plt.plot(x, y2, label="sin(x)")
plt.plot(x, y3, label="cos(x)")

plt.title("Mathematical Functions")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.legend()
plt.grid()
plt.show()


# 11. Customizing Graphs
x = [1, 2, 3, 4, 5]
y = [10, 25, 15, 30, 40]

plt.figure(figsize=(8, 5))

plt.plot(
    x,
    y,
    color="red",
    linewidth=2,
    marker="o",
    markersize=8,
    linestyle="-"
)

plt.title("Customized Graph", fontsize=16)
plt.xlabel("X Axis", fontsize=12)
plt.ylabel("Y Axis", fontsize=12)

plt.xticks([1, 2, 3, 4, 5])
plt.yticks(range(0, 51, 10))

plt.grid(True)
plt.savefig("custom_graph.png")
plt.show()


# 12. Multiple Data Comparisons
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 120, 180, 200]
expenses = [80, 100, 90, 130, 150]

plt.plot(months, sales, marker="o", label="Sales")
plt.plot(months, expenses, marker="s", label="Expenses")

plt.title("Sales vs Expenses")
plt.xlabel("Months")
plt.ylabel("Amount")
plt.legend()
plt.grid()
plt.show()
