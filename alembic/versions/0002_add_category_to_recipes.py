"""add category to recipes

Revision ID: 0002_add_category
Revises: 0001_initial
Create Date: 2025-10-30 00:05:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0002_add_category"
down_revision: Union[str, None] = "0001_initial"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("recipes", sa.Column("category", sa.String(length=100), nullable=True))


def downgrade() -> None:
    op.drop_column("recipes", "category")
