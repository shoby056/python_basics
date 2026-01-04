#Recursive Function
def factorial(n):
    if n==1:
        return 1
    return n * factorial(n-1)
print(factorial(9))

#Lambda Functions
add=lambda a,b :a+b
print(add(10,20))

square=lambda a :a**2
print(square(9))

# def add(a,b):
#     return a+b
# print(add(6,9))

# nested functions
def atm_machine(pin):
    def verify():
        if pin=="1234":
            return "log in"
       
        else:
            return "incorrect pin"
    return verify()
print(atm_machine("1234")) 
print(atm_machine("1234")) 

def outer(name):
    def inner():
        return f"my name is {name}"
    return inner()
print(outer("shoby"))






