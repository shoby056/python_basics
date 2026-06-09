# Query parameters:
# Add extra information send in the url after a ?
from fastapi import FastAPI
app=FastAPI()
@app.get("/items")
def get_item(name:str):
    return{"item_name",name}

# multiple query parameters
