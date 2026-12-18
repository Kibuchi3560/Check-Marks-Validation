
### Class Definition and Object Creation
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)


# Creation of objects 
# student1 = Student("John", 75)
# student2 = Student("Alice", 85)

# # Calling the display method for each student
# student1.display()
# student2.display()


### Inheritance
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")


# Create a Dog object
dog = Dog()

# Dog inherits eat() from Animal and also has its own bark() method
dog.eat()
dog.bark()
