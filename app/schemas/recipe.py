from typing import List
from pydantic import BaseModel, Field, ConfigDict


class RecipeBase(BaseModel):
    title: str = Field(min_length=2, max_length=255)
    description: str | None = Field(default=None, max_length=1024)
    category: str | None = Field(default=None, max_length=100)


class RecipeCreate(RecipeBase):
    ingredient_ids: List[int] = []


class RecipeUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=255)
    description: str | None = Field(default=None, max_length=1024)
    category: str | None = Field(default=None, max_length=100)
    ingredient_ids: List[int] | None = None


class RecipePublic(RecipeBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    owner_id: int
    ingredients: list[dict] | None = None
