# optional query parameters
# from fastapi import FastAPI
# app=FastAPI()
# @app.get("/users")
# def get_user(name:str=None):
#     return{"name":"name"}

# required query parameters
from fastapi import FastAPI
app=FastAPI()
# @app.get("/users")
# def get_user(name:str):
#     return{"name":name}


# default  value
# @app.get("/users")
# def get_user(name:str="Shoby"):
#         return{"name":name}



# type validation
# @app.get("/users")
# def get_user(age:int):
#         return{"age":age}
@app.get("/products")
def product(
    category:str,
    page:int,
    price:float
):
    return{"category":category,"page":page,"price":price}