# class Person:
#     def __init__(self,fname,lname):
#         self.firstname=fname
#         self.lastname=lname

#     def printname(self):
#         print(self.firstname,self.lastname)
    
# class Student(Person):
#       def __init__(self,fname,lname):
#         #    Person.__init__(self,fname,lname)
#            super().__init__(fname,lname)
# x=Student("Hussain","Zaidi")
# x.printname()

class Person:
    def __init__(self,fname,lname):
        self.firstname=fname
        self.lastname=lname

    def printname(self):
        print(self.firstname,self.lastname)
    
class Student(Person):
      def __init__(self,fname,lname,year):
        #    Person.__init__(self,fname,lname)
           super().__init__(fname,lname)
           self.year=year
      def welcome(self):
           print(f"my name is {self.firstname} and my cast is {self.lastname} i was born in {self.year}")
x=Student("Hussain","Zaidi" ,2022)
x.welcome()