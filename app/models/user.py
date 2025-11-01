from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String

from app.db.session import Base
from app.db.base import TimestampMixin, SoftDeleteMixin


class User(Base, TimestampMixin, SoftDeleteMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str] = mapped_column(String(255))

    recipes = relationship("Recipe", back_populates="owner", cascade="all, delete-orphan")
