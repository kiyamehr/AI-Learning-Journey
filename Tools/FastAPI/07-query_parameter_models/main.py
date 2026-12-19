from typing import Annotated, Literal

from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

app = FastAPI()

# class FilterParams(BaseModel):
#     model_config = {"extra": "forbid"} # prevent adding extra query

#     limit: int = Field(100, gt=0, le=100)
#     offset: int = Field(0, ge=0)
#     order_by: Literal["created_at", "updated_at"] = "created_at"
#     tags : list[str] = []

# @app.get("/items/")
# async def read_items(
#     field_query: Annotated[FilterParams, Query()]

#     ):
#     return field_query


class Pagination(BaseModel):
    limit: int = Field(100, gt=0, le=100)
    offset: int = Field(0, ge=0)


class Filter(BaseModel):
    tags: list[str] = []


@app.get("/items/")
async def read_items(
    pagination: Annotated[Pagination, Query()],
    filters: Annotated[Filter, Query()],
    search: str | None = None,
):
    return {"pagination": pagination, "filters": filters, "search": search}
