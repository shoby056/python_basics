# #Multiple inheritence
# class Father:
#     def quality1(self):
#         print("Strong and hardworking")
# class Mother:
#     def quality2(self):
#         print("kind and caring")
# class Child(Father,Mother):
#     def owner(self):
#         print("smar and intelligent")

# obj=Child()
# obj.quality1()
# obj.quality2()
# obj.owner()


i = 1
total = 0
while i <= 50:
    if i % 2 == 0:
        total += i
    i += 1
print("Sum of even numbers from 1 to 50 is:", total)
