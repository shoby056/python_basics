import numpy as np
# arr=np.array([1,2,4,7])
# print(arr.dtype)

# arr=np.array(["apple","banana"])
# print(arr.dtype)


# arr=np.array([1,2,3],dtype="S")
# print(arr)
# print(arr.dtype)


# arr=np.array([1,2,3],dtype="i4")
# print(arr.dtype)


arr=np.array([1.1,2.1,3.1])
newarr=arr.astype(int)
print(newarr)
print(newarr.dtype)


arr=np.array([1,0,3])
newarrr=arr.astype(bool)
print(newarrr)


arr=np.array([1,2,3])
z=arr.copy()
arr[0]=99
print(arr)
print(z)

arr=np.array([1,2,3])
a=arr.view()
arr[1]=66
print(arr)
print(a)



arr=np.array([1,2,3])
x=arr.copy()
y=arr.view()

print(x.base)
print(y.base)