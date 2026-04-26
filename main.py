from fastapi import FastAPI
app = FastAPI()
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

@app.post("/user")
def create_user(user: User):
    return {"user": user}
@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/item")
async def root():
    return {"message":"here are your items"}

