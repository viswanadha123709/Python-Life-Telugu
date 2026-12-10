
# ==========================================
# PYTHON OBJECT-ORIENTED PROGRAMMING (OOP)
# ==========================================


# ==========================================
# 1. CLASS AND OBJECT
# ==========================================

# Class is a blueprint for creating objects.
# Object is an instance of a class.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student("Ravi", 21)
s2 = Student("Kiran", 22)

s1.display()
s2.display()


# ==========================================
# 2. CONSTRUCTOR
# ==========================================

# __init__() is called automatically when an object is created.

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)


e1 = Employee("Ravi", 30000)
e1.display()


# ==========================================
# 3. INSTANCE VARIABLES
# ==========================================

# Instance variables belong to individual objects.

class Car:

    def __init__(self, brand, price):
        self.brand = brand
        self.price = price


c1 = Car("BMW", 5000000)
c2 = Car("Audi", 4500000)

print(c1.brand)
print(c2.brand)


# ==========================================
# 4. CLASS VARIABLES
# ==========================================

# Class variables are shared through the class.

class College:

    college_name = "Aditya University"

    def __init__(self, name):
        self.name = name


s1 = College("Ravi")
s2 = College("Kiran")

print(s1.college_name)
print(s2.college_name)


# ==========================================
# 5. INSTANCE METHODS
# ==========================================

class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)


s1 = Student("Ravi")
s1.display()


# ==========================================
# 6. CLASS METHODS
# ==========================================

class Employee:

    company = "ABC"

    @classmethod
    def change_company(cls, name):
        cls.company = name


Employee.change_company("XYZ")

print(Employee.company)


# ==========================================
# 7. STATIC METHODS
# ==========================================

class Calculator:

    @staticmethod
    def add(a, b):
        return a + b


print(Calculator.add(10, 20))


# ==========================================
# 8. INHERITANCE
# ==========================================

# Child class inherits properties and methods
# from parent class.

class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


d = Dog()

d.eat()
d.bark()


# ==========================================
# 9. TYPES OF INHERITANCE
# ==========================================

# A. Single Inheritance

class Parent:

    def display(self):
        print("Parent Class")


class Child(Parent):
    pass


c = Child()
c.display()


# B. Multilevel Inheritance

class A:

    def show_a(self):
        print("Class A")


class B(A):

    def show_b(self):
        print("Class B")


class C(B):

    def show_c(self):
        print("Class C")


obj = C()

obj.show_a()
obj.show_b()
obj.show_c()


# C. Multiple Inheritance

class Father:

    def father_skill(self):
        print("Driving")


class Mother:

    def mother_skill(self):
        print("Cooking")


class Child(Father, Mother):
    pass


obj = Child()

obj.father_skill()
obj.mother_skill()


# D. Hierarchical Inheritance

class Animal:

    def eat(self):
        print("Eating")


class Dog(Animal):
    pass


class Cat(Animal):
    pass


d = Dog()
c = Cat()

d.eat()
c.eat()


# ==========================================
# 10. METHOD OVERRIDING
# ==========================================

# Child class provides its own implementation
# of a parent class method.

class Animal:

    def sound(self):
        print("Animal makes sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


d = Dog()
d.sound()


# ==========================================
# 11. POLYMORPHISM
# ==========================================

# Same method name, different behavior.

class Dog:

    def sound(self):
        print("Bark")


class Cat:

    def sound(self):
        print("Meow")


animals = [Dog(), Cat()]

for i in animals:
    i.sound()


# ==========================================
# 12. METHOD OVERLOADING (USING DEFAULT VALUES)
# ==========================================

# Python does not support traditional
# method overloading by defining multiple
# methods with the same name.

class Calculator:

    def add(self, a, b, c=0):
        return a + b + c


obj = Calculator()

print(obj.add(10, 20))
print(obj.add(10, 20, 30))


# ==========================================
# 13. ENCAPSULATION
# ==========================================

# Binding data and methods together.
# Name mangling can be used to restrict
# direct access to internal attributes.

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance


b = BankAccount(1000)

b.deposit(500)

print("Balance:", b.get_balance())


# ==========================================
# 14. GETTERS AND SETTERS
# ==========================================

class Student:

    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks")


s = Student(80)

print(s.get_marks())

s.set_marks(90)

print(s.get_marks())


# ==========================================
# 15. PROPERTY DECORATOR
# ==========================================

class Student:

    def __init__(self, marks):
        self._marks = marks

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self._marks = value


s = Student(80)

print(s.marks)

s.marks = 95

print(s.marks)


# ==========================================
# 16. ABSTRACTION
# ==========================================

# Hiding implementation details and exposing
# only essential functionality.

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):

    def pay(self, amount):
        print("Paid using UPI:", amount)


class Card(Payment):

    def pay(self, amount):
        print("Paid using Card:", amount)


p1 = UPI()
p2 = Card()

p1.pay(1000)
p2.pay(2000)


# ==========================================
# 17. SUPER KEYWORD
# ==========================================

# super() accesses parent class methods
# and constructors.

class Parent:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Parent:", self.name)


class Child(Parent):

    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def display(self):
        super().display()
        print("Age:", self.age)


c = Child("Ravi", 21)
c.display()


# ==========================================
# 18. COMPOSITION
# ==========================================

# Strong ownership: Car creates and owns Engine.

class Engine:

    def start(self):
        print("Engine Started")


class Car:

    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()


c = Car()
c.start_car()


# ==========================================
# 19. AGGREGATION
# ==========================================

# Weak ownership: Department receives
# an existing Professor object.

class Professor:

    def __init__(self, name):
        self.name = name


class Department:

    def __init__(self, professor):
        self.professor = professor


p = Professor("Ravi")
d = Department(p)

print(d.professor.name)


# ==========================================
# 20. ASSOCIATION
# ==========================================

# Two independent objects are connected
# through a relationship.

class Teacher:

    def __init__(self, name):
        self.name = name

    def teach(self, student):
        print(self.name, "teaches", student.name)


class Student:

    def __init__(self, name):
        self.name = name


t = Teacher("Ravi")
s = Student("Kiran")

t.teach(s)


# ==========================================
# 21. DEPENDENCY
# ==========================================

# A class temporarily uses another class
# to perform an operation.

class Printer:

    def print_data(self, data):
        print("Printing:", data)


class Report:

    def generate(self):
        print("Report Generated")


    def print_report(self, printer):
        printer.print_data("Student Report")


r = Report()
p = Printer()

r.print_report(p)


# ==========================================
# 22. MAGIC / DUNDER METHODS
# ==========================================

class Student:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name


s = Student("Ravi")

print(s)


# ==========================================
# 23. OPERATOR OVERLOADING
# ==========================================

class Number:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


n1 = Number(10)
n2 = Number(20)

print(n1 + n2)


# ==========================================
# 24. OBJECT COMPARISON
# ==========================================

class Student:

    def __init__(self, marks):
        self.marks = marks

    def __eq__(self, other):
        return self.marks == other.marks


s1 = Student(90)
s2 = Student(90)

print(s1 == s2)


# ==========================================
# 25. isinstance() AND issubclass()
# ==========================================

class Animal:
    pass


class Dog(Animal):
    pass


d = Dog()

print(isinstance(d, Dog))
print(isinstance(d, Animal))

print(issubclass(Dog, Animal))


# ==========================================
# 26. OBJECT DELETION
# ==========================================

class Demo:

    def __init__(self):
        print("Object Created")

    def __del__(self):
        print("Object Cleanup")


obj = Demo()

del obj


# ==========================================
# 27. MRO - METHOD RESOLUTION ORDER
# ==========================================

class A:

    def show(self):
        print("A")


class B(A):

    def show(self):
        print("B")


class C(A):

    def show(self):
        print("C")


class D(B, C):
    pass


obj = D()

obj.show()

print(D.mro())


# ==========================================
# END OF OOP
# ==========================================
