class School:
    def timing(self):
        print("school timing is 8am to 2pm")
class Teacher(School):
    def teach(self):
        print("Teacher is teaching")

class Student(School):
    def study(self):
        print("Student is studying")

t=Teacher()
s=Student()

t.timing()
t.teach()
s.timing()
s.study()