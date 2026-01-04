
def name(**details):
    for key,value in details.items():
        print(key,":",value)

name(brand="bmw",model=2000)      

#         6/2=3 remainder 0
#         3/2=1 remainder 1
#         1/2=0 remainder 1

# a=6
# print(bin(a))

def student(name,age):
    print(name,age)
student("shoaib",19) #positional
student(name="shoby",age=19 ) #keywords arguments


x=10
def func():
    y=5
    print(x+y)
func()    