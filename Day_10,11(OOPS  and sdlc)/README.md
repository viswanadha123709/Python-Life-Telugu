
# Python OOP and Software Development Life Cycle (SDLC)

# PART 1: OBJECT-ORIENTED PROGRAMMING (OOP)

## 1. What is OOP?

Object-Oriented Programming is a programming approach where we organize code using classes and objects.

It helps us write reusable, maintainable and organized code.

### Real-World Example

Consider a car:

- Car is a class.
- BMW is an object.
- Color and price are attributes.
- Start and stop are methods.

## 2. Class and Object

### Class
A class is a blueprint used to create objects.

### Object
An object is an instance of a class.

```python
class Student:
    def display(self):
        print("Hello")

s1 = Student()
s1.display()
```

## 3. Constructor

A constructor initializes object data.

Python uses `__init__()` for initialization.

```python
class Student:
    def __init__(self, name):
        self.name = name

s1 = Student("Ravi")
print(s1.name)
```

### What is self?

`self` refers to the current object.

It allows us to access the attributes and methods of that object.

## 4. Attributes and Variables

### Instance Variables

Variables that belong to individual objects.

```python
class Student:
    def __init__(self, name):
        self.name = name
```

Each object can have a different name.

### Class Variables

Variables shared through the class.

```python
class Student:
    college = "Aditya University"
```

## 5. Types of Methods

| Method | Description | First Parameter |
|---|---|---|
| Instance Method | Works with object data | self |
| Class Method | Works with class data | cls |
| Static Method | Utility method related to class | None automatically |

### Instance Method

```python
class Student:
    def display(self):
        print("Student")
```

### Class Method

```python
class Student:
    college = "ABC"

    @classmethod
    def change(cls, name):
        cls.college = name
```

### Static Method

```python
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b
```

## 6. Four Main Pillars of OOP

The four major pillars are:

1. Encapsulation
2. Inheritance
3. Polymorphism
4. Abstraction

### A. Encapsulation

Encapsulation means combining data and methods inside a class and controlling how data is accessed or modified.

Example: Bank Account.

A user should not directly modify the bank balance. Instead, they should use deposit and withdrawal methods.

Python naming conventions:

| Syntax | Meaning |
|---|---|
| name | Public attribute |
| _name | Protected-style convention |
| __name | Name-mangled attribute |

Python does not enforce strict private or protected access.

### B. Inheritance

Inheritance allows one class to acquire the properties and methods of another class.

- Parent class: Base class.
- Child class: Derived class.

Example: Animal → Dog.

#### Types of Inheritance

| Type | Description |
|---|---|
| Single | One parent and one child |
| Multilevel | A class inherits from another derived class |
| Multiple | One child inherits from multiple parents |
| Hierarchical | Multiple children inherit from one parent |
| Hybrid | Combination of inheritance types |

### C. Polymorphism

Polymorphism means one interface or method name can represent different behaviors.

Example:
- Dog → Bark
- Cat → Meow

Both can have a method called `sound()` but implement it differently.

#### Method Overriding

A child class provides its own implementation of a parent class method.

#### Method Overloading

Traditional method overloading means defining multiple methods with the same name but different parameter lists.

Python does not support traditional method overloading directly.

We can achieve similar behavior using:
- Default arguments
- `*args`
- `**kwargs`

### D. Abstraction

Abstraction means hiding implementation details and exposing only essential functionality.

Example: Payment System.

A user calls `pay()` without needing to know the internal payment processing logic.

Python supports abstraction using the `abc` module.

Important terms:

- ABC: Abstract Base Class.
- @abstractmethod: Declares an abstract method.
- Concrete class: Implements required abstract methods.

## 7. super() Keyword

`super()` is used to access methods and constructors from the parent class according to Python's method resolution order.

```python
class Parent:
    def display(self):
        print("Parent")

class Child(Parent):
    def display(self):
        super().display()
        print("Child")
```

## 8. Relationships Between Classes

### Association

A general relationship between two independent classes.

Example: Teacher teaches Student.

Neither object needs to own the other.

### Aggregation

A weak whole-part relationship.

Example: Department has Professor.

The Professor can exist independently of the Department.

### Composition

A strong whole-part relationship.

Example: Car contains Engine.

The Engine is treated as an internal part of the Car.

### Dependency

One class temporarily uses another class to perform an operation.

Example: Report uses Printer to print a report.

### Comparison

| Relationship | Meaning |
|---|---|
| Association | General connection |
| Aggregation | Weak ownership |
| Composition | Strong ownership |
| Dependency | Temporary usage |

Note: These relationships describe design intent. Python does not automatically enforce object ownership or lifetimes.

## 9. Dunder / Magic Methods

Dunder means double underscore.

These are special methods used to define how objects behave with built-in Python operations.

| Method | Purpose |
|---|---|
| __init__() | Initializes an object |
| __str__() | Returns readable string representation |
| __repr__() | Returns developer-oriented representation |
| __len__() | Defines behavior of len() |
| __add__() | Defines behavior of + |
| __eq__() | Defines behavior of == |
| __lt__() | Defines behavior of < |
| __del__() | Finalization hook |

## 10. Operator Overloading

Operator overloading allows operators to work with user-defined objects.

Example:

```python
def __add__(self, other):
    return self.value + other.value
```

Here, `+` works with custom objects because of `__add__()`.

## 11. isinstance() and issubclass()

### isinstance()

Checks whether an object belongs to a class or its subclasses.

```python
isinstance(obj, Student)
```

### issubclass()

Checks whether a class is derived from another class.

```python
issubclass(Dog, Animal)
```

## 12. MRO (Method Resolution Order)

MRO defines the order in which Python searches for methods in inheritance.

It is especially important in multiple inheritance.

```python
print(D.mro())
```

Python uses the C3 linearization algorithm to determine MRO.

## 13. OOP Advantages

- Code reusability.
- Better organization.
- Easier maintenance.
- Controlled access to data.
- Flexibility through polymorphism.
- Better modeling of real-world systems.

---

# PART 2: SOFTWARE DEVELOPMENT LIFE CYCLE (SDLC)

## 14. What is SDLC?

SDLC stands for Software Development Life Cycle.

It is a step-by-step process followed by software development teams to plan, design, develop, test, deploy and maintain software.

### Real-World Example

Suppose you want to develop an online shopping application like Amazon.

You don't directly start writing code. First, you understand requirements, design the application, develop it, test it and finally release it.

## 15. Phases of SDLC

### 1. Planning

Decide what software needs to be developed, its purpose, budget, resources and timeline.

Example: Planning an online shopping application.

### 2. Requirement Analysis

Collect and understand what users and customers expect from the software.

Example:
- User registration.
- Login.
- Product search.
- Add to cart.
- Online payment.

The requirements are often documented in an SRS (Software Requirement Specification).

### 3. Design

Decide how the software will be structured.

Includes:
- UI/UX design.
- Database design.
- System architecture.
- API design.

Example: Designing login pages, product pages and database tables.

### 4. Development / Implementation

Developers write the actual code based on the design.

Example:
- Frontend using React.
- Backend using Django.
- Database using PostgreSQL.

### 5. Testing

Check whether the software works correctly and identify bugs.

Types:
- Unit Testing.
- Integration Testing.
- System Testing.
- Acceptance Testing.
- Regression Testing.
- Performance Testing.
- Security Testing.

Example: Checking whether login works correctly with valid and invalid passwords.

### 6. Deployment

Release the application to users or the production environment.

Example: Hosting the shopping application on a cloud server.

### 7. Maintenance

Maintain the software after deployment.

Includes:
- Fixing bugs.
- Adding new features.
- Improving performance.
- Updating security.

Example: Adding a new payment option after the application is released.

## 16. Different SDLC Models

SDLC models describe different approaches to organizing software development.

### A. Waterfall Model

Development happens phase by phase. One phase is generally completed before the next begins.

Best for: Projects with clear and stable requirements.

### B. Agile Model

Software is developed in small iterations called sprints. Feedback is collected regularly.

Best for: Projects where requirements can change frequently.

### C. Spiral Model

Development happens in repeated cycles, with special focus on risk analysis.

Best for: Large and high-risk projects.

### D. V-Model

Each development phase has a corresponding testing phase.

Best for: Projects requiring strict verification and validation.

### E. Iterative Model

Software is developed through repeated cycles, improving the product in each iteration.

Best for: Projects where the product evolves gradually.

## 17. Important Software Testing Types

| Testing | Explanation |
|---|---|
| Unit Testing | Tests individual components |
| Integration Testing | Tests interaction between components |
| System Testing | Tests the complete application |
| Acceptance Testing | Checks whether requirements are satisfied |
| Regression Testing | Checks whether new changes broke existing features |
| Performance Testing | Checks speed and stability under workload |
| Security Testing | Identifies security vulnerabilities |

## 18. Important SDLC Terms

| Term | Meaning |
|---|---|
| SRS | Software Requirement Specification |
| UI | User Interface |
| UX | User Experience |
| QA | Quality Assurance |
| Bug | Error or defect in software |
| Prototype | Early working model of software |
| Deployment | Releasing software |
| Maintenance | Updating and supporting software |
| Sprint | Fixed development period in Agile |
| Version Control | Tracking changes in source code using tools like Git |

## 19. SDLC vs STLC

| SDLC | STLC |
|---|---|
| Software Development Life Cycle | Software Testing Life Cycle |
| Covers complete software development | Focuses on software testing |
| Includes planning, design, development, testing, deployment and maintenance | Includes test planning, test design, test execution and test closure |
| Involves developers, testers and stakeholders | Mainly involves testing professionals |

## 20. Advantages of SDLC

- Provides a structured development process.
- Improves software quality.
- Helps manage time and budget.
- Reduces development risks.
- Makes project management easier.
- Helps deliver software according to requirements.

---

# PART 3: PRACTICE QUESTIONS

## OOP Practice

1. Create a Student class with name, age and display method.
2. Create a BankAccount class with deposit and withdrawal methods.
3. Implement all five types of inheritance.
4. Demonstrate method overriding using Animal and Dog.
5. Implement encapsulation using a private balance.
6. Create an abstract Payment class with UPI and Card implementations.
7. Demonstrate association, aggregation, composition and dependency.
8. Create a class that overloads the + operator.

## SDLC Practice

1. Explain all seven SDLC phases using an online shopping application.
2. Compare Waterfall and Agile models.
3. Explain the difference between SDLC and STLC.
4. Explain the importance of requirement analysis.
5. Why is software testing necessary?
6. Compare the Spiral Model and V-Model.

---

# PART 4: QUICK REVISION

## OOP Concepts

| Concept | Main Purpose |
|---|---|
| Class | Blueprint |
| Object | Instance of a class |
| Constructor | Initializes object |
| Inheritance | Code reusability |
| Polymorphism | Different behaviors |
| Encapsulation | Controlled data access |
| Abstraction | Hiding implementation details |
| Composition | Strong ownership |
| Aggregation | Weak ownership |
| Association | General connection |
| Dependency | Temporary usage |

## SDLC Phases

1. Planning
2. Requirement Analysis
3. Design
4. Development
5. Testing
6. Deployment
7. Maintenance

## Conclusion

OOP helps organize Python programs using classes, objects and relationships.

SDLC helps organize the complete software development process, from understanding requirements to maintaining the released application.
