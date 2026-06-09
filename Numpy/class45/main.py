import numpy as np
# arr=np.array([1,2,3,4,5,6])
# newarr=np.array_split(arr,7)
# print(newarr[4])

# 2d arrays

# arr=np.array([[1,2],[3,4],[5,6],[7,8],[9,10],[11,12]])
# newarr=np.array_split(arr,3)
# print(newarr)

arr=np.array([
    [1,2,3],
     [4,5,6],
      [7,8,9],
      [10,11,12],
      [13,14,15],
      [16,17,18]

      
])
newarr=np.array_split(arr,3)
print(newarr)