from pydantic import BaseModel, Field, ConfigDict


class IngredientBase(BaseModel):
    name: str = Field(min_length=2, max_length=255)


class IngredientCreate(IngredientBase):
    pass


class IngredientUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=255)


class IngredientPublic(IngredientBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
