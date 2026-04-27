from fastapi import FastAPI
import random

app = FastAPI()

quotes = [
    {
        "id":1,
        "text":"Not all those who wander are lost.",
        "author":"J.R.R. Tolkien"
    },
    {
        "id":2,
        "text":"Fortune favors the bold.",
        "author":"Virgil"
    },
    {
        "id":3,
        "text":"The journey itself is the reward.",
        "author":"Chinese Proverb"
    },
    {
        "id":4,
        "text":"A ship in harbor is safe, but that is not what ships are built for.",
        "author":"John A. Shedd"
    },
    {
        "id":5,
        "text":"Adventure is worthwhile.",
        "author":"Aesop"
    },
    {
        "id":6,
        "text":"To travel is to live.",
        "author":"Hans Christian Andersen"
    }
]

@app.get("/")
def home():
    return {"message": "Adventure Quotes API working - Citas de aventura API funcionando"}

@app.get("/quotes")
def get_quotes():
    return quotes

@app.get("/quotes/random")
def random_quote():
    return random.choice(quotes)

@app.post("/quotes")
def add_quote(quote: dict):
    quote["id"] = len(quotes) + 1
    quotes.append(quote)

    return {
        "message": "Frase agregada",
        "data": quote
    }

@app.get("/quotes/{quote_id}")
def get_quote(quote_id: int):
    for quote in quotes:
        if quote["id"] == quote_id:
            return quote

    return {"error": "Not found"}

@app.delete("/quotes/{quote_id}")
def delete_quote(quote_id: int):
    for quote in quotes:
        if quote["id"] == quote_id:
            quotes.remove(quote)
            return {"message": "Frase eliminada"}

    return {"error": "Not found"}