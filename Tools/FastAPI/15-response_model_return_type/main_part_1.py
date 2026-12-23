from fastapi import FastAPI
from typing import Any
from pydantic import BaseModel, EmailStr

app = FastAPI()


class Item(BaseModel):
    name: str
    desctiption: str | None = None
    price: float
    tax: float | None = None
    tags: list[str] = []


# @app.post('/items/')
# async def create_item(item: Item) -> Item:
#     return item

# @app.get('/items/')
# async def read_item() -> list[Item]:
#     return [
#         Item(name="Colt Revolver", price = 42.0),
#         Item(name="Desert Eagle", price = 99.0)
#     ]


# @app.post('/items/', response_model = Item)
# async def create_item(item: Item) -> Any:
#     return item

# @app.get('/items/', responst_model = list[Item])
# async def read_item() -> Any:
#     return [
#         Item(name="Colt Revolver", price = 42.0),
#         Item(name="Desert Eagle", price = 99.0)
#     ]


# class UserIn(BaseModel):
#     name: str
#     password: str
#     email: EmailStr
#     full_name: str | None = None


# class UserOut(BaseModel):
#     name: str
#     email: EmailStr
#     full_name: str | None = None

# @app.post('/items/', response_model=UserOut)
# async def create_user(user: UserIn) -> UserIn:
#     return user


class BaseUser(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None = None


class UserIn(BaseUser):
    password: str


@app.post("/user/")
async def create_user(user: UserIn) -> BaseUser:
    return user
