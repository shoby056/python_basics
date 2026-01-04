# numbers=[11,22,33,44,55]
# print(numbers)

# # access element
# print(numbers[2])
# # change item
# numbers[1]=55
# print(numbers)
# # add element
# numbers.append(88)
# print(numbers)

# # remove element
# numbers.remove(44)
# print(numbers)


# array module
import array
numbers=array.array('i',[8,2,8,7,6])
print(numbers)

# access
print(numbers[2])

# insert
numbers.insert(3,66)
print(numbers)
# add 
numbers.append(8)
print(numbers)

# pop
numbers.pop()
print(numbers)

# for loop
nums=[1,3,8,9,7,9]
for num in nums:
    print(num)
# while loop
i=0
while i <len(nums):
    print(nums[i])
    i+=1

numberss=[10,20,30,40,50]
print(len(numbers))
print(min(numberss))
print(max(numberss))
print(sum(numberss))
print(numberss[::-1])








