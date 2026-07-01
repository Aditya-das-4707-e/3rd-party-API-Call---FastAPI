# 

from starlette import requests
from urllib3 import response
from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

#GET all data
@app.get("/post")
def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail="Post not found")
    return response.json()

#GET single post
@app.get("/post/{id}")
def get_post(id: int):
    url = f"https://jsonplaceholder.typicode.com/posts/{id}"
    response = requests.get(url)
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail="Post not found")
    return response.json()
