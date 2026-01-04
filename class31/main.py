# # Age calculator
# from datetime import date
# y=int(input("Enter Birth year:"))
# m=int(input("Enter Birth month:"))
# d=int(input("Enter Birth Day:"))
# dob=date(y,m,d)
# today=date.today()
# age=today.year -dob.year

# if (today.month,today.day) < (dob.month,dob.day):
#     age-=1

# print("age",age)


# import time
# print("Press enter to start")
# input()
# start=time.time()

# print("Press enter to stop")
# input()
# end=time.time()


# elapsed=end-start
# print(f"time pass {elapsed : 2f} seconds")


import random
letters="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers="0123456789"
symbols="!@#$%^&*"
all_characters=letters+numbers+symbols
length=int(input("Password Length:"))

password=""
for i in range(length):
    password+= random.choice(all_characters)
print(password)


