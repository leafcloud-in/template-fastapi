"""A small FastAPI service, ready to deploy on LeafCloud from its Dockerfile."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FastAPI template", version="0.1.0")


class Item(BaseModel):
    id: int
    name: str
    price: float


# Sample data so the API answers something useful right away. Replace it with your own storage.
ITEMS: dict[int, Item] = {
    1: Item(id=1, name="Notebook", price=4.5),
    2: Item(id=2, name="Pen", price=1.2),
}


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello from FastAPI on LeafCloud", "docs": "/docs"}


@app.get("/healthz")
def health() -> dict[str, str]:
    """LeafCloud checks this path to decide the app is up."""
    return {"status": "ok"}


@app.get("/items")
def list_items() -> list[Item]:
    return list(ITEMS.values())


@app.get("/items/{item_id}")
def read_item(item_id: int) -> Item:
    item = ITEMS.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
