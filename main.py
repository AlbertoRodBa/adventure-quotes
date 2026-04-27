from fastapi import FastAPI
import random

app = FastAPI()

quotes = [
    {"id":1,"text":"Not all those who wander are lost.","author":"J.R.R. Tolkien"},
    {"id":2,"text":"Fortune favors the bold.","author":"Virgil"}
]

@app.get("/")
def home():
    return {"message":"Adventure Quotes API working"}

@app.get("/quotes")
def get_quotes():
    return quotes

@app.get("/quotes/random")
def random_quote():
    return random.choice(quotes)