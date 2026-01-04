class Person:
    def __init__(self,name,age):
        self.name=name
        self.__age=age  
# getter method
    def get_age(self):
        return self.__age
    # setter method
    def set_age(self,age):
        if age > 0:
            self.__age=age
        else:
            print("address must be positive")
p1=Person("hussain",40)
print(p1.get_age())

p1.set_age(40)
# print(p1.get_age())



# inner classes

# class Outer:
#     def __init__(self):
#         self.outere_name="Outer class"
#     class Inner:
#         def __init__(self):
#          self.inner_name="Innere class"

#         def show(self):
#              print("inner class method")

# out=Outer()
# inner = out.Inner()
# inner.show()



class Outer:
    def __init__(self):
        self.name="hussain"
    class Inner:
        def __init__(self,outer):
         self.outer=outer

        def show(self):
             print(f"outer class name:{self.outer.name}")

out=Outer()
inner = out.Inner(out)
inner.show()
