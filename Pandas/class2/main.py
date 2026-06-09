import pandas as pd
# # Series=1 coloumn
# a=[1,4,8]
# myvar=pd.Series(a)
# print(myvar)


# # Labels=index
# w=[5,9,5]
# var=pd.Series(w, index=["a","b","c"])
# print(var)
# print(var["c"])


# # dictionary
# marks={"hussain":90,"hasan":91,"shoaib":92}
# print(pd.Series(marks))

# marks={"hussain":90,"hasan":91,"shoaib":92}
# print(pd.Series(marks,index=["hasan","shoaib"]))


# dataFrame
# data={
#     "colors":["red","green","black"],
#     "opacity":[77,88,90]
# }
# myvar=pd.DataFrame(data)
# print(myvar)



class Car:
    def __init__(self,name):
        self.name=name
    def __str__(self):
        return f"my car is {self.name}"
c1=Car("BMW")
print(c1)
