

class Person:

    def __init__(self,name):
        self.name = name 

    def greet(self):
        return f"Hello, I am {self.name}"


class Student(Person):

    def study(self):
        return f"{self.name} is studying"


student = Student("Sangam")

print(student.greet())

print(student.study())


