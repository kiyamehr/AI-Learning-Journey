from typing import Annotated

from fastapi import Cookie, Header, FastAPI
from pydantic import BaseModel

app = FastAPI()

# cookie models ---------
class Cookies(BaseModel):
    model_config = {"extra": "forbid"}

    session_id: str
    fatebook_tracker: str | None = None
    googall_tracker: str | None = None
    
class Preferences(BaseModel):
    theme: str
    locale: str

# header models ----------

class CommonHeaders(BaseModel):
    model_config = {"extra" : "forbid"}
    
    host: str
    save_data: bool
    if_modified_since: str | None = None
    traceparent: str | None = None
    x_tag: list[str] = []

class ClientHeaders(BaseModel):
    x_client_name: str
    x_client_version: str

@app.get('/items/')
async def read_items(
    cookies: Annotated[Cookies, Cookie()],
    headers: Annotated[CommonHeaders, Header()], # convert_underscores=False
    client: Annotated[CommonHeaders | None,  Header()] = None,
    preferences: Annotated[Preferences | None, Cookie()] = None,
):
    
    return {
        'cookies': cookies,
        'preferences': preferences,
        'headers': headers,
        'client' : client
    }