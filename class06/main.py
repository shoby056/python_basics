# set1={"ant",1,"banana",0}
# set2={False ,"hussain",1,True}
# set3=set1.intersection(set2)
# print(set3)

# # difference()
# sett1={1,2,3,4,8}
# sett2={1,2,3,4,5,6,}
# # sett3=set1.difference(set2)
# sett3= sett2 - sett1
# print(sett3)

# difference_update()
set1 = {"apple", "banana" , "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.difference_update(set2)
print(set1)
# symmetric difference()

o={1,2,3,4}
n={3,4,5,6}
print(o ^ n)