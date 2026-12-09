from fastapi import FastAPI

app = FastAPI()

# @app.get("/item/{item_id}")
# async def read_item(item_id: int):
#     return {'item_id' : item_id}

# @app.get("/users/me")
# async def read_user_me():
#     return {"user_id" : "the current user"}

# @app.get("/users/{user_id}")
# async def read_user(user_id: str):
#     return {"user_id" : user_id}

# #? --- cannot be redifined ---
# @app.get("/users")
# async def read_users():
#     return ["Rick", "Morty"]

# @app.get("/users")
# async def read_users2():
#     return ["Bean", "Elfo"]

# ? --- Enumeration ---
from enum import StrEnum


#? to make constants
class ModelName(StrEnum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


app = FastAPI()


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):

    if model_name is ModelName.alexnet:
        return {"model": model_name, "message": "Deep Learning FTW"}

    if model_name.value == ModelName.lenet:
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}


# @app.get("/files/{file_path:path}")
# async def read_file(file_path: str):
#     return {"file_path": file_path}
