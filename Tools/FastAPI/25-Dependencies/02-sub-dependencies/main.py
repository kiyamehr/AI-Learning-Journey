from typing import Annotated

from fastapi import Cookie, Depends, FastAPI

app = FastAPI()

def query_extractor(q: str | None = None):
    return q

def query_or_cookie_extractory(
    q: Annotated[str, Depends(query_extractor)],
    last_query: Annotated[str | None, Cookie()] = None
):
    if not q:
        return last_query
    return q


@app.get("/items/")
async def read_items(
    query_or_default: Annotated[str, Depends(query_or_cookie_extractory)]
):
    return {"q_or_cookie": query_or_default}


#? where you know you need the dependency to be called at every step (possibly multiple \
    #? times) in the same request instead of using the "cached" value
# async def needy_dependency(
#     fresh_value: Annotated[str, Depends(get_value, use_cache=False)],
# ):
#     return {"fresh_value": fresh_value}