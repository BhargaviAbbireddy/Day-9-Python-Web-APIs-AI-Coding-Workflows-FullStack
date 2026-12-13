from fastapi import FastAPI

app = FastAPI()

ITEMS = [
    {"id": 1, "name": "Laptop"},
    {"id": 2, "name": "Monitor"},
]


@app.get("/items")
def get_items():
    return ITEMS
