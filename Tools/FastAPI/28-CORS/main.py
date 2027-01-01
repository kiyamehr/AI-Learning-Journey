from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]

app.add_middleware(
    CORSMiddleware,
    # ["*"] for any origin
    allow_origins=origins,
    # if cookies should be supported
    allow_credentials=True,
    # wild card (*) = allow all
    allow_methods=["*"],  # POST, GET, ...
    allow_headers=["*"],
)


@app.get("/")
async def main():
    return {"message": "hello world"}
