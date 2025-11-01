from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String

from app.db.session import Base
from app.db.base import TimestampMixin, SoftDeleteMixin


class Ingredient(Base, TimestampMixin, SoftDeleteMixin):
    __tablename__ = "ingredients"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True)

    recipes = relationship(
        "Recipe",
        secondary="recipe_ingredients",
        back_populates="ingredients",
    )
