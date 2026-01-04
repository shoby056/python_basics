class Person:
    def info(self):
        print("Person class")
class Student(Person):
    def study(self):
        print("Student studying")
class Teacher(Person):
    def teach(self):
        print("Teacher teaching")
class TeachingAssistant(Student,Teacher):
    def assist(self):
        print("Teacher assistng class")
ta=TeachingAssistant()
ta.info()
ta.study()
ta.teach()
ta.assist()
