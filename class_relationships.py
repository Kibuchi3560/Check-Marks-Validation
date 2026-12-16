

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

