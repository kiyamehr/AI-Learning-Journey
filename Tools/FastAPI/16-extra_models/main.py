from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()


# class UserIn(BaseModel):
#     name: str
#     password: str
#     email: EmailStr
#     full_name: str | None = None


# class UserOut(BaseModel):
#     name: str
#     email: EmailStr
#     full_name: str | None = None


# class UserInDB(BaseModel):
#     name: str
#     hashed_password: str
#     email: EmailStr
#     full_name: str | None = None

class BaseUser(BaseModel):
    name: str
    email: EmailStr
    full_name: str | None = None

class UserIn(BaseUser):
    password: str

class UserOut(BaseUser):
    pass

class UserInDB(BaseUser):
    hashed_password: str

def fake_password_hasher(raw_password: str):
    return "super_secret" + raw_password


def fake_save_user(user_in: UserIn):
    hashed_password = fake_password_hasher(user_in.password)
    user_in_db = UserInDB(**user_in.model_dump(), hashed_password=hashed_password)
    return user_in_db


@app.post("/user/", response_model=UserOut)
async def create_user(user_in: UserIn):
    user_save = fake_save_user(user_in)
    return user_save
