

# ONE TO MANY RELATIONSHIP

from os import name
import re

from attrs import frozen


class Author:
    def __init__(self, name):
        self.name = name
        self.books = []

    def assign_books(self, book):
        if book not in self.books:
            self.books.append(book)
        if book.author is not self:
            book.author = self


class Book:
    def __init__(self, title):
        self.title = title
        self.author = None

    def assign_author(self, author):
        if self not in author.books:
            author.books.append(self)
        if self.author is not author:
            self.author = author



# MANY TO MANY RELATIONSHIP

class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []

    def enroll(self, course):
        if course not in self.courses:
            self.courses.append(course)
        if self not in course.students:
            course.students.append(self)


class Course:
    def __init__(self, title):
        self.title = title
        self.students = []

    def enroll_student(self, student):
        if student not in self.students:
            self.students.append(student)
        if self not in student.courses:
            student.courses.append(self)

# USE OF SETTER AND GETTER METHODS
class Book:
    def __init__(self, title):
        self._title = title

    @property
    def title(self):
        print("Getting title...")
        return self._title
    
    @title.setter
    def title(self, value):
        print(f"Setting title... {value}")
        self._title = value

b1 = Book("Python Programming")
print(b1.title)  # Getting title... Python Programming
b1.title = "Advanced Python"
print(b1.title)  

#Encapsulation ==> for variable hiding and restricting access to certain attributes or methods of a class. It is achieved by using private attributes (prefixing with double underscores) and providing public getter and setter methods to access and modify those attributes.
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private attribute

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

p1 = BankAccount("Alice", 1000)
print(p1.balance)
p1.deposit(500)
p1.withdraw(200)
print(p1.balance)

#Inheritance ==> allows a class (child class) to inherit attributes and methods from another class (parent class). It promotes code reusability and establishes an "is-a" relationship between classes.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclasses must implement this method.")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    @property
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):
    @property
    def speak(self):
        return f"{self.name} says Meow!"

dog1 = Dog("Buddy", "Golden Retriever")
cat1 = Cat("Whiskers")

print(dog1.speak)
print(dog1.name)
print(cat1.speak)

## __setattr__ and __getattr__ methods are special methods in Python that allow you to customize the behavior of attribute access and assignment for objects of a class. They are part of Python's data model and can be overridden to implement custom behavior when attributes are accessed or set.

class Widget:
    def __setattr__(self, name, value):
        print(f"Setting attribute '{name}' to '{value}'")
        object.__setattr__(self, name, value)

w = Widget()  # Setting attribute 'color' to 'blue'
w.color = "red"  # Setting attribute 'color' to 'red'  
print(w.color)  # red

# class Frozen:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         self._frozen = True  # Flag to indicate that the object is frozen

#     def __setattr__(self, name, value):
#         if getattr(self, "_frozen", False):
#             raise AttributeError(f"{type(self).__name__} object is frozen. Cannot modify attribute '{name}'.")
#         object.__setattr__(self, name, value)

# f = Frozen("Alice", 30)
# print(f.name, f.age)  # Alice 30

# f.name = "Bob"  # Raises AttributeError: Cannot modify attribute 'name' of a frozen object.
# f.age = 35  # Raises AttributeError: Cannot modify attribute 'age' of a frozen object.
# f._frozen = False  # Unfreeze the object
# f.name = "Bob"  # Now it works

# print(f.name, f.age)  # Bob 30

## Locking ino some atribute while others remain mutable 
class Config:
    _mutable = frozenset({"counter"})

    def __init__(self, host, port):
        self._host = host
        self._port = port
        self.counter = 0
        self._frozen = True

    def __setattr__(self, name, value):
        if getattr(self, "_frozen", False) and name not in self._mutable:
            raise AttributeError( f"Cannot set {name}")
        object.__setattr__(self, name, value)

    def __repr__(self):
        return (f"Host: {self._host}, Port {self._port}, and Counter {self.counter}")

        
a = Config("localhost" , 800)
a.counter = 3
print(a)


#Use of @dataclass(frozen = True) similar to locking as the initial way
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: float
    y: float

p = Point(39, 20)
print (p.x , p.y)

## Use of hasattr method to lock on one.
## Lock the end date only as the other attributes remain mutable
class Trip_deails:
    def __init__(self, start_date, end_date, location):
        self.start_date = start_date
        self._end_date = end_date
        self.location = location

    @property
    def end_date (self):
        return self._end_date

    @end_date.setter
    def end_date(self, value):
        if hasattr(self, "_end_date"):
            raise ValueError("End date is already set")
        self._end_date = value

    def __repr__(self):
        return f"Trip from {self.start_date} to {self.end_date} in {self.location}"

customer_trip1 = Trip_deails("2024-06-01", "2024-06-10", "Paris")
print(customer_trip1)
customer_trip1.end_date = "2024-06-15"  # Raises ValueError: End date is already set
customer_trip1.location = "London"  # This is allowed
print(customer_trip1)

      
    
        



