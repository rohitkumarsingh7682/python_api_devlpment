
from fastapi import FastAPI , Query

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/about/{user_id}")
def about(user_id: int):
    return {"message": f"This is a simple FastAPI application for user {user_id}."}


#simple parameter query 
@app.get("/products")
def get_products(category:str , limit: int = 10):
    return {"category": category, "limit": limit , "message": f"Fetching {limit} products from category {category}."}


