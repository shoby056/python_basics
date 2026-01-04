from functools import reduce
prices=[2,3,8,5]
total=reduce(lambda x,y : x+y,prices)
print(total)

product=reduce(lambda x ,y: x*y,prices)
print(product)

def func(a,b):
    """
     it return sum of two numbers
     parameters
     a (int)
     b(int)
    """
    return a+b
print(func(5,8))