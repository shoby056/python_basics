# dict constructor
pakistan= dict(independence="14 August",color="green",population=251)
print(pakistan)

# accessing Elements
student={
    "name":"Shoaib",
    "age" : 20,
    "gpa":3.3
}
print(student["gpa"])
#adding element
student["color"]="red"
print(student)

# update or change
student["name"]="Hussain"
print(student)



#get method
x=student.get("age")
print(x)
#keys()
y=student.keys()
print(y)

# values()
v=student.values()
print(v)

#Items     return elements as tuple and list
w=student.items()
print(w)


