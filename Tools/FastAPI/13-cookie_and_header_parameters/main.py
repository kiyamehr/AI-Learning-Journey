from typing import Annotated

from fastapi import Cookie, Header, FastAPI

app = FastAPI()

#? Coodie Parameters:
@app.get('/items/')
async def read_items(ads_id: Annotated[str | None, Cookie()] = None):
    return {'ads_id', ads_id}

@app.get('/items/')
async def read_items(user_agent: Annotated[str | None, Header()] = None):
    return {'user_agent': user_agent}

# to disable auto _ to - conversion    
@app.get('/items/')
async def read_items(user_agent: Annotated[str | None, Header(convert_underscores=False)] = None):
    return {'user_agent': user_agent}

# you can have multiple headers

@app.get('/items/')
async def read_items(x_token: Annotated[list[str] | None, Header()] = None):
    return {'x_token': x_token}