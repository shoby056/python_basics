class School:
    def __init__(self,school_name):
        self.school_name=school_name
    def show_school(self):
        print(f"School Name: {self.school_name}")

class Teacher(School):
    def __init__(self,school_name,teacher_name,course):
        super().__init__(school_name)
        self.teacher_name=teacher_name
        self.course=course

    def show_teacher(self):
        print(f"Teacher Name : {self.teacher_name}")
        print(f"Course : {self.course}")

class Student(Teacher):
    def __init__(self,school_name,teacher_name,course,student_name,grade):
        super().__init__(school_name,teacher_name,course)
        self.student_name=student_name
        self.grade=grade

    
    def show_student(self):
        print(f"Student Name : {self.student_name}")
        print(f" Grade : {self.grade}")

s1=Student("ABS School","Muhammad Shoaib","math","Hussain","A+")

s1.show_school()
s1.show_teacher()
s1.show_student()





