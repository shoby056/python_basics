thisset={"apple",1,"mango","apple",True,2,False,0}
print(thisset)
# add()
thisset.add("hussain")
print(thisset)

# update()
colors={"red","green"}
thisset.update(colors)
print(thisset)

list=[10,20,20]
thisset.update(list)
print(thisset)
# remove()
thisset.remove(20)
print(thisset)
# discard()
thisset.discard("toy")
print(thisset)
# pop() random value
thisset.pop()
print(thisset)
# clear()
thisset.clear()
print(thisset)
# del keyword
# name={1,2,3}
# print(name)
# del name
# print(name)

# union() or |
set1={"a","n","q"}
set2={1,2,3,4}
set3=set2.union(set1)
print(set3)

set4=set2 | set1 
print(set4)


q=("h","t")
set6=set1.union(q)
print(set6)


# intersection() or &
du={1,2,3,4,5}
duu={3,4,5}
# duuu=du.intersection(duu)
ee=du & duu
print(ee)

# print(duuu)