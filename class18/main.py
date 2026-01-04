# class Myclass:
#     x=5
# # print(Myclass)
# p1=Myclass()
# print(p1.x)

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
     return f"my name is{self.name} and my age is {self.age}"

p2=Person(" hussain",18)   
# print(p2)

p2.age=20
print(p2)

# del p2.name
# print(p2)

del p2
print(p2)


class Hussain:
   pass