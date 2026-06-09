from fastapi import FastAPI

app = FastAPI()

@app.get("/about")
def about():
    return {
        "name": "Hello Shoaib",
        "goal": "I want to become an AI Engineer"
    }