

# ONE TO MANY RELATIONSHIP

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