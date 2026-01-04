#check if key exists
car ={
    "brand":"BMWM4",
    "model":"BMW",
    "Year":2025

}
# add key value
car["name"]="hussain"
# Update()
car.update({"Year":2023})
print(car)

if "color" in car:
    print("Yes this key is available")
else:
    print("not ")


#Removing Elements
#pop()
# car.pop("brand")
# print(car)
# #popitem()
# car.popitem()
# print(car)

# # del keyword
# del car["model"]
# print(car)
 
# del car
# print(car)
car.clear()
print(car)