def myfunc(n):
  return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)

# 100-50=50
# 50-50=0
# 65-50=15
# 82-50=32
# 23-50=-27

# 0,15,27,32,50
# 50,65,23,82,100





# Loop through a dictionary
student={
  "name":"Hussain",
  "id":231,
  "gpa":2.8
}
for x in student:
  print(x)
#   keys()
for z in student.keys():
  print(z)

# directly access
for a in student:
  print(student[a])
# values()
for i in student.values():
  print(i)

# Items()  
for n,m in student.items():
  print(n,m)

mystudent=student.copy() 
print(mystudent)

# Nested Dictionary
Laptop={
  "Laptop1":{
    "brand":"Mac",
    "Gen":7
  },

  "Laptop2":{
    "brand":"hp",
    "Gen":9
  },

  "Laptop3":{
    "brand":"Dell",
    "Gen":10
  }
}
print(Laptop)

print(Laptop["Laptop2"]["Gen"])
print(Laptop["Laptop1"]["Gen"])

print(Laptop["Laptop2"])
  