arr=[
   [[1,2,3],[4,5,6]], #depth or layer
   [[7,8,9],[10,11,12]], #depth or layer
   [[13,14,15],[16,17,18]], #depth or layer
]
# print(arr)
# # acess
# print(arr[1][1][0])

# # update
# arr[2][1][1]=19
# print(arr)

# loop
for depth in arr:
    # print(depth)
    for row in depth:
        # print(row)
        for col in row:
            print(col)


import numpy as np

arr=np.array([
    [[2,3,7],[2,6,9]],
    [[2,3,7],[2,6,9]],
    [[2,3,7],[2,6,9]]
])
print(arr)
print("shape:",arr.shape)

