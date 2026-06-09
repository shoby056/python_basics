# Online Course Management Api

from fastapi import FastAPI
from typing import Optional
app=FastAPI()
courses={
    1:{
        "title":"Python",
        "category":"Programming",
        "price":5000
    },

    2:{
        "title":"Fastapi",
        "category":"Backend",
        "price":7000
        
    },

    3:{
        "title":"Nextjs",
        "category":"Frontend",
        "price":8000
    },

    4:{
        "title":"React Native",
        "category":"Mobile",
        "price":10000
    }
}
# Home Route
@app.get("/")
def home():
    return{
        "message":"Welcome to Online Course Api"
    }
# Get All Courses
@app.get("/courses")
def get_courses():
    return courses

# path parameters
@app.get("/courses/{course_id}")
def get_course(course_id:int):
    return courses.get(course_id,"Course not found")

