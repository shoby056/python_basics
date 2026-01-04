# f=open(filename,mode='r',buffering,encoding=None,errors=None,newline=None,closefd=True)

f = open('hello.txt', mode='r', buffering=10, encoding='utf-8')
# if f:
#     print("succeffuly")
# print(f.read())
# f.close()
# cp1252

# print("file name is :",f.encoding())
# f.close()

print(f.readable())
f.close()



