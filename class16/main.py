# access
marks=[
    [45,77,66],
    [65,67,86],
    [50,98,78]

]
print(marks)
print(marks[0][2])
print(marks[2][1])

# update
# names=[
#     ["a","b","c"],
#      ["d","d","e"]
# ]
# names[1][1]="l"
# print(names)

# loop thurough 2d arrays
names=[
    ["a","b","c"],
     ["d","d","e"]
]
for row in names:
 
    for element in row:
        print(element )
        



board=[
    ["X","O","X"],
    ["O","X","O"],
    ["O","X","X"]
]
for row in board:
    print(row)


# a=(1,2,3)
# b=list(a)
# print(b)
# b[2]=7
# a=tuple(b)
# print(a)