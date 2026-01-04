#Map
# def to_percentage(marks):
#     return (marks/50) *100
# marks=[20,40,35]
# percentages=list[map(to_percentage,marks)]
# print(percentages)

# numbers=[2,3,4,5]
# squared=list(map(lambda a: a**2,numbers))
# print(squared)

#Filter()
marks=[40,21,17,20,50,80,90]
passes=list(filter(lambda x : x % 2==0,marks))
print(passes)

