from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl

app = FastAPI()


class Image(BaseModel):
    url: HttpUrl
    name: str


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    # tags : list = []
    # tags : list[str] = []
    tags: set[str] = set()

    # image: Image | None = None
    image: list[Image] | None = None  # ? list of images


class Offer(BaseModel):
    name: str
    description: str | None = None
    price: float
    item: list[Item]


# @app.put("/items/{item_id}")
# async def update_item(item_id: int, item: Item):
#     results = {"item_id": item_id, "item": item}
#     return results


# @app.post("/offers/")
# async def create_offer(offer: Offer):
#     return offer


# @app.post("/images/multiple/")
# async def create_multiple_images(images: list[Image]):
#     return images


@app.post("/index-weights/")
async def create_index_weights(
    weights: dict[int, float],
):  # ? Dict with key: int, value: float
    return weights


# ? what would be expected sth like:
response_body = {
    "name": "Foo",
    "description": "The pretender",
    "price": 42.0,
    "tax": 3.2,
    "tags": ["rock", "metal", "bar"],
    "image": {"url": "http://example.com/baz.jpg", "name": "The Foo live"},
}
