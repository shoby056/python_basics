# f=open("data.txt","r")
# # print(f.read())

# # readline()
# print(f.readline())

# # readlines()

# write
# f=open("data.txt","w")
# f.write("hello my name is shoby")
# f.close()

# append
# f=open("data.txt","a")
# f.write("\n iam doing software engineering")
# f.close()


# #  with open
# with open("data.txt","r") as f:
#     print(f.read())


# import os
# if os.path.exists("data.txt"):
#     print("file exists")
# else :
#     print("not found")

# delete
# import os
# os.remove("data.txt")

f=open("data.txt","w")
for i in range(5):
    name=input("enter name:")
    f.write(name +"\n")
f.close()

