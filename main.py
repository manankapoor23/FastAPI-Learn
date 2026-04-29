from fastapi import FastAPI
app = FastAPI()
from pydantic import BaseModel
from fastapi.params import Body
from typing import Optional
import random


class Post(BaseModel):
    title:str
    content:str
    published: bool = True
    ranking: Optional[int] = None


my_posts = [
        {"title": "First Post", "content": "This is my first post content", "published": True, "ranking": 1},
        {"title": "Second Post", "content": "Learning FastAPI is fun", "published": True, "ranking": 2},
        {"title": "Third Post", "content": "Python is awesome", "published": False, "ranking": 3},
        {"title": "Fourth Post", "content": "API development made easy", "published": True, "ranking": 4},
]

@app.get("/")
async def root():
    return {"message": "Hello World"}

## this is the get api endpoint 
@app.get("/posts")
def get_posts():
    return {"data": my_posts}

## this is the creating post api endpoint with POST , it returns a line which 
@app.post("/posts")
def create_post(post:Post):
    post_dict = post.model_dump()
    post_dict['id']=random.randint(0,100000)
    my_posts.append(post_dict)
    return {"data":post_dict}

