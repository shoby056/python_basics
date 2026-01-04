print(3+7)
print("3" + "7")

# method overriding
class animal:
    def sound(self):
        print("some animal sound")
class dog(animal):
    def sound(self):
        print("bark")
class cat(animal):
    def sound(self):
        print("meow")

a=animal()
a.sound()
d=dog()
d.sound()
c=cat()
c.sound()

