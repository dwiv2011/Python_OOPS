
---

````md
# Python OOP Notes

---

# 1. Core Python Principle

> **Everything in Python is an object, and every object belongs to a class.**

Examples:

```python
type(5)        # int
type("hello")  # str
type([])       # list
````

Even built-ins are objects:

```python
x = 10
print(type(x))
```

Output

```
<class 'int'>
```

Meaning:

```
10 → object
int → class
```

---

# 2. Naming Conventions (PEP-8)

Python follows **PEP-8 style guidelines**.

| Style      | Format                 | Example       |
| ---------- | ---------------------- | ------------- |
| PascalCase | First letter capital   | `MyClass`     |
| camelCase  | First letter small     | `myVariable`  |
| snake_case | words separated by `_` | `my_function` |

Recommended usage:

| Item        | Convention |
| ----------- | ---------- |
| Class names | PascalCase |
| Functions   | snake_case |
| Methods     | snake_case |
| Variables   | snake_case |
| Constants   | UPPER_CASE |

Example

```python
class BankAccount:
    
    def get_balance(self):
        pass
```

---

# 3. Constructor

A **constructor** is a special method automatically executed when an object is created.

In Python the constructor is:

```
__init__()
```

Example

```python
class Student:

    def __init__(self,name):
        self.name = name
```

Usage

```python
s = Student("Deepak")
```

Execution flow

```
Student() → object created
__init__() → automatically executed
```

Purpose of constructor

* initialize variables
* set default values
* start processes

Example

```python
class ATM:

    def __init__(self):
        print("ATM started")
```

---

# 4. Instance Variables

Instance variables are variables **specific to each object**.

Defined inside constructor.

Example

```python
class Car:

    def __init__(self,color):
        self.color = color
```

Usage

```python
c1 = Car("Red")
c2 = Car("Blue")
```

Memory representation

```
c1 → color = Red
c2 → color = Blue
```

Why called instance variable?

Because every **instance (object)** has its own copy.

---

# 5. Class Variables (Static Variables)

Class variables are **shared among all objects**.

Example

```python
class ATM:

    country_code = "+91"
```

All objects use same value.

Example

```python
a1 = ATM()
a2 = ATM()

print(a1.country_code)
print(a2.country_code)
```

Output

```
+91
+91
```

---

# Example (Object Counter)

```python
class Atm:

    __counter = 1

    def __init__(self):

        self.__balance = 0
        self.__pin = None

        self.sno = Atm.__counter
        Atm.__counter = self.sno + 1
```

Purpose

```
Object1 → sno = 1
Object2 → sno = 2
Object3 → sno = 3
```

---

# 6. Special / Magic / Dunder Methods

Dunder = **Double UnderScore**

Format

```
__methodname__()
```

These methods are **automatically triggered by Python**.

Examples

| Method      | Purpose                      |
| ----------- | ---------------------------- |
| **init**    | constructor                  |
| **str**     | object string representation |
| **add**     | + operator                   |
| **sub**     | - operator                   |
| **mul**     | * operator                   |
| **truediv** | / operator                   |

---

## **str**()

Used when printing an object.

Without it:

```python
print(obj)
```

Output

```
<__main__.Test object at 0x0000021>
```

With it:

```python
def __str__(self):
    return "Student Object"
```

Output

```
Student Object
```

---

## Operator Overloading

Example

```python
class Number:

    def __init__(self,x):
        self.x = x

    def __add__(self,other):
        return self.x + other.x
```

Usage

```python
a = Number(5)
b = Number(10)

print(a + b)
```

Output

```
15
```

---

# 7. Four Pillars of OOP

```
Encapsulation
Inheritance
Polymorphism
Abstraction
```

---

# 8. Encapsulation

Encapsulation = **binding data and methods together and protecting data**.

Example

```python
class Bank:

    def __init__(self):
        self.__balance = 1000
```

Private variable

```
__balance
```

Access via method

```python
def get_balance(self):
    return self.__balance
```

Usage

```python
b = Bank()
print(b.get_balance())
```

---

# Python Privacy Concept

Python does **not enforce true private variables**.

Instead it uses **name mangling**.

Example

```
__balance
```

Internally stored as

```
_ClassName__variable
```

Example

```
_Atm__balance
```

Access possible

```python
obj._Atm__balance
```

But this is **not recommended**.

---

# 9. Getter and Setter

Used to control access to variables.

Example

```python
def get_pin(self):
    return self.__pin
```

Setter

```python
def set_pin(self,new_pin):

    if type(new_pin)==str:
        self.__pin=new_pin
```

Purpose

* validation
* security
* maintain integrity

---

# 10. Inheritance

Inheritance allows **a class to reuse code from another class**.

Relationship

```
IS-A relationship
```

Example

```
Car IS-A Vehicle
Dog IS-A Animal
```

Example

```python
class Parent:

    def show(self):
        print("Parent")

class Child(Parent):
    pass
```

Usage

```python
c = Child()
c.show()
```

---

# What Can Be Inherited

* methods
* variables
* constructors

What cannot be inherited

* private members

---

# 11. Types of Inheritance

## Single Inheritance

```
Parent → Child
```

Example idea

```
User → Student
```

---

## Multilevel Inheritance

```
Grandparent → Parent → Child
```

Example

```
Person → Employee → Manager
```

---

## Multiple Inheritance

```
Parent1 + Parent2 → Child
```

Example

```
Phone + Computer → SmartDevice
```

Python resolves conflicts using

```
MRO (Method Resolution Order)
```

---

## Hierarchical Inheritance

```
Parent → Child1
Parent → Child2
Parent → Child3
```

Example

```
Vehicle → Car
Vehicle → Bike
Vehicle → Truck
```

---

## Hybrid Inheritance

Combination of multiple types.

```
        A
       / \
      B   C
       \ /
        D
```

This may lead to **diamond problem**.

Python solves using **C3 Linearization (MRO)**.

---

# 12. Relationship Between Classes

Two types

## Inheritance

```
IS-A relationship
```

Example

```
Car IS-A Vehicle
```

---

## Aggregation

```
HAS-A relationship
```

Example

```
Customer HAS-A Address
```

Example

```python
class Address:
    pass

class Customer:

    def __init__(self,address):
        self.address = address
```

---

# 13. Polymorphism

Polymorphism means **many forms**.

Types

1. Method overriding
2. Method overloading
3. Operator overloading

---

## Method Overriding

Child replaces parent method.

```python
class Animal:

    def sound(self):
        print("Animal sound")

class Dog(Animal):

    def sound(self):
        print("Bark")
```

---

## Method Overloading

Same method name with different parameters.

Python **does not support traditional overloading**.

Example

```python
class Geometry:

    def area(self,radius):
        return 3.14 * radius * radius

    def area(self,l,b):
        return l*b
```

Only **last method remains**.

Solution

```python
def area(self,a,b=None):

    if b is None:
        return 3.14*a*a
    else:
        return a*b
```

---

# 14. Abstraction

Abstraction hides internal implementation.

Implemented using

```
abc module
```

Example

```python
from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass
```

Child must implement method.

---

# 15. Method Resolution Order (MRO)

Used when multiple inheritance exists.

Check using

```python
ClassName.mro()
```

Example

```python
class A: pass
class B(A): pass
class C(A): pass
class D(B,C): pass

print(D.mro())
```

---

# 16. Python Object Mutability

Mutable objects

```
list
dict
set
class objects
```

Immutable

```
int
str
tuple
float
```

Example

```python
a = [1,2]
a.append(3)
```

---

# 17. Final Concept Summary

```
Python OOP
│
├── Class
├── Object
├── Constructor
│
├── Variables
│   ├── Instance
│   └── Class
│
├── Encapsulation
├── Inheritance
├── Polymorphism
└── Abstraction
```

---

# 18. Advanced Concepts (Important)

* `@staticmethod`
* `@classmethod`
* `super()`
* MRO
* Operator overloading
* Aggregation vs Composition
* Python memory model

```
