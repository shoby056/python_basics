from fastapi import FastAPI
app=FastAPI()
# def add(a,b):
#     return a+b

# # api route
# @app.get("/add")
# def add_numbers(a: int ,b:int):
#     result=add(a,b)
#     return {
#         "sum":result
#     }
# # type hint
# def add(a:int,b:int)->int:
#     return a+b

# # function with dictionary(api style)
# def get_user():
#     return{
#         "name":"hussain",
#         "age":20
#     }

# import asyncio
# async def hello():
#     print("hello")





# function
def create_user(name:str,age:int):
    return{
        "name":"shoby",
        "age":20,
        "status":"created"
    }
@app.get("/create-user")
def user(name:str,age:int):
    return create_user(name,age)

