from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.security import get_current_user
from app.db.session import get_session
from app.models.user import User
from app.models.ingredient import Ingredient
from app.schemas.ingredient import IngredientCreate, IngredientUpdate, IngredientPublic
from app.utils.pagination import PageParams, Page

router = APIRouter()


@router.post("/", response_model=IngredientPublic, status_code=status.HTTP_201_CREATED)
async def create_ingredient(payload: IngredientCreate, _: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    exists = await session.execute(select(Ingredient).where(Ingredient.name == payload.name, Ingredient.is_deleted.is_(False)))
    if exists.scalar_one_or_none() is not None:
        raise HTTPException(status_code=400, detail="Ingredient already exists")
    ing = Ingredient(name=payload.name)
    session.add(ing)
    await session.commit()
    await session.refresh(ing)
    return ing


@router.get("/", response_model=Page)
async def list_ingredients(params: PageParams = Depends(), session: AsyncSession = Depends(get_session)):
    base_q = select(Ingredient).where(Ingredient.is_deleted.is_(False)).order_by(Ingredient.id)
    total = (await session.execute(select(func.count()).select_from(select(Ingredient).where(Ingredient.is_deleted.is_(False)).subquery()))).scalar_one()
    offset = (params.page - 1) * params.page_size
    result = await session.execute(base_q.offset(offset).limit(params.page_size))
    items = [IngredientPublic.model_validate(obj) for obj in result.scalars().all()]
    return Page(items=items, total=total, page=params.page, page_size=params.page_size)


@router.get("/{ingredient_id}", response_model=IngredientPublic)
async def get_ingredient(ingredient_id: int, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Ingredient).where(Ingredient.id == ingredient_id, Ingredient.is_deleted.is_(False)))
    ing = result.scalar_one_or_none()
    if ing is None:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    return ing


@router.put("/{ingredient_id}", response_model=IngredientPublic)
async def update_ingredient(ingredient_id: int, payload: IngredientUpdate, _: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Ingredient).where(Ingredient.id == ingredient_id, Ingredient.is_deleted.is_(False)))
    ing = result.scalar_one_or_none()
    if ing is None:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    if payload.name is not None:
        ing.name = payload.name
    await session.commit()
    await session.refresh(ing)
    return ing


@router.delete("/{ingredient_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_ingredient(ingredient_id: int, _: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Ingredient).where(Ingredient.id == ingredient_id, Ingredient.is_deleted.is_(False)))
    ing = result.scalar_one_or_none()
    if ing is None:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    ing.soft_delete()
    await session.commit()
    return None
