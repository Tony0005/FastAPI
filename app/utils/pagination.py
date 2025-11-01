from typing import Any, Sequence
from pydantic import BaseModel, Field


class PageParams(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=10, ge=1, le=100)


class Page(BaseModel):
    items: list[Any]
    total: int
    page: int
    page_size: int
