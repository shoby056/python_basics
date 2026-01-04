import numpy as np
arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12])
# newarr=arr.reshape(3,4)   2d array
newarr=arr.reshape(4,3,2)  #3d array
print(newarr)




# flatening (sab ko 1 line )
arr=np.array([[1,2,3],[4,5,6]])
print(arr.reshape(-1))