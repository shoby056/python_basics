# Path Parameter:
# path parameters are used  to get data from the url itself
from fastapi import FastAPI
app=FastAPI()
@app.get("/user/{user_id}")
def get_user(user_id:int):
    return{"user_id":user_id}


@app.get("/user/{student_id}")
def get_student(student_id:int):
    return{"student_id":student_id}


