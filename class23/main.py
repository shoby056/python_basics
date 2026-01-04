class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def show_details(self):
        print(f"Name: {self.name} , Salary : {self.salary}")
class Manager(Employee):
    def manage(self):
        print(f"{self.name} manages the team")
class Developer(Employee):
    def develop(self):
        print(f"{self.name} writes the code")
class designer(Employee):
    def design(self):
        print(f"{self.name} create designs")
m=Manager("Hussain",60000)
d=Developer("Hassan",80000)
dn=designer("Ali",67879)

m.show_details()
m.manage()
d.show_details()
d.develop()
dn.show_details()
dn.design()