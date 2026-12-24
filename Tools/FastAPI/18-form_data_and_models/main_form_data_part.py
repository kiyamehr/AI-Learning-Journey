from fastapi import FastAPI, Form
from typing import Annotated

app = FastAPI()


@app.post("/login/")
async def login(username: Annotated[str, Form()], password: Annotated[str, Form()]):
    return {"username": username}


@app.post("/preferences/")
async def update_preferences(subscribe: Annotated[bool, Form] = None):
    return {"subscribe": subscribe}
