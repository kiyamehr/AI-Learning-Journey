from fastapi import FastAPI

app = FastAPI()

# @app.get('/items/')
# async def read_item(q: str | None = None):
#     result = {'items' : [{'item_id' : 'kia'}, {'item_id' : 'mmd'}]}
    
#     if q:
#         result.update({'q': q})
    
#     return result

#? limiting query length
from fastapi import FastAPI, Query
from typing import Annotated

# @app.get('/items/')
# async def read_items(q: Annotated[str | None, Query(max_length=50)] = None):
# async def read_items(q: Annotated[str | None, Query(min_length=3, max_length=50)] = None):
# async def read_items(q: Annotated[str | None, Query(min_length=3, max_length=50, pattern="^fixedquery$")] = None):
# async def read_items(q: Annotated[str, Query(min_length=3)] = 'fixedquery'):
# async def read_items(q: Annotated[str, Query(min_length=3)]):
    
#     results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
#     if q:
#         results.update({"q": q})
#     return results


# @app.get('/items/')
# async def read_items(q: Annotated[list[str] | None, Query()] = None):
#     query_items = {'q': q}
#     return query_items


# @app.get('/items/')
# async def read_items(q: Annotated[list[str] | None, Query()] = ['kiamehr', 'mmd']):
#     query_items = {'q': q}
#     return query_items

# @app.get("/items/")
# async def read_items(
#     q: Annotated[str | None, Query(title="Query string", min_length=3)] = None,
# ):
#     results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
#     if q:
#         results.update({"q": q})
#     return results

# @app.get("/items/")

# async def read_items(
#     q: Annotated[
#         str | None,
#         Query(
#             title="Query string",
#             description="Query string for the items to search in the database that have a good match",
#             min_length=3,
#         ),
#     ] = None,
# ):
#     results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
#     if q:
#         results.update({"q": q})
#     return results

# @app.get("/items/")
# async def read_items(q: Annotated[str | None, Query(alias="item-query")] = None):
    # results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    # if q:
        # results.update({"q": q})
    # return results
    
    
# @app.get("/items/")
# async def read_items(
#     q: Annotated[
#         str | None,
#         Query(
#             alias="item-query",
#             title="Query string",
#             description="Query string for the items to search in the database that have a good match",
#             min_length=3,
#             max_length=50,
#             pattern="^fixedquery$",
#             deprecated=True, # the docs will show this as deprecated
#         ),
#     ] = None,
# ):
#     results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
#     if q:
#         results.update({"q": q})
#     return results

# @app.get("/items/")
# async def read_items(
#     hidden_query: Annotated[str | None, Query(include_in_schema=False)] = None,
# ):
#     if hidden_query:
#         return {"hidden_query": hidden_query}
#     else:
#         return {"hidden_query": "Not found"}

import random
from typing import Annotated

from fastapi import FastAPI
from pydantic import AfterValidator


data = {
    "isbn-9781529046137": "The Hitchhiker's Guide to the Galaxy",
    "imdb-tt0371724": "The Hitchhiker's Guide to the Galaxy",
    "isbn-9781439512982": "Isaac Asimov: The Complete Stories, Vol. 2",
}

def check_valid_id(id: str):
    
    if not id.startswith(('imdb-', 'isbn-')):
        raise ValueError('Invalid ID format, it must start with "isbn-" or "imdb-"')
    return id

@app.get('/items')
async def read_items(id: Annotated[str | None, AfterValidator(check_valid_id)] = None):
    if id:
        item = data.get(id)
    else:
        id, item = random.choice(list(data.items()))
    
    return {'id': id, 'name': item}