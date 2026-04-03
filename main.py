from fastapi import FastAPI
from typing import Optional

app = FastAPI()

@app.get('/')
async def read_root():
    return {
        "message": "Welcome to the Bookly API"
    }

@app.get('/greet')
async def greet_name(name: Optional[str] = 'User', age: int=0) -> dict:
    return { 
        "message": f"Welcome {name} your {age} years old"
    }

@app.post('/create_book')
async def create_book():
    pass