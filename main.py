from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    items = {
        1: {"name": "Laptop", "price": 75000},
        2: {"name": "Phone", "price": 25000},
        3: {"name": "Headphones", "price": 2000},
    }
    item = items.get(item_id, {"error": "Item not found"})
    return {"item_id": item_id, "details": item, "query": q}
