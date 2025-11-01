from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from app.core.security import get_current_user
from app.db.session import get_session
from app.models.user import User
from app.models.recipe import Recipe, recipe_ingredients
from app.models.ingredient import Ingredient
from app.schemas.recipe import RecipeCreate, RecipeUpdate, RecipePublic
from app.utils.pagination import PageParams, Page

router = APIRouter()


def ensure_owner(resource_owner_id: int, user: User):
    if resource_owner_id != user.id:
        raise HTTPException(status_code=403, detail="Not allowed to modify this resource")


@router.post("/", response_model=RecipePublic, status_code=status.HTTP_201_CREATED)
async def create_recipe(payload: RecipeCreate, current_user: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    recipe = Recipe(title=payload.title, description=payload.description, owner_id=current_user.id, category=payload.category)
    if payload.ingredient_ids:
        result = await session.execute(select(Ingredient).where(Ingredient.id.in_(payload.ingredient_ids), Ingredient.is_deleted.is_(False)))
        recipe.ingredients = result.scalars().all()
    session.add(recipe)
    await session.commit()
    await session.refresh(recipe, ["ingredients"])
    recipe_dict = {
        "id": recipe.id,
        "title": recipe.title,
        "description": recipe.description,
        "category": recipe.category,
        "owner_id": recipe.owner_id,
        "ingredients": [{"id": ing.id, "name": ing.name} for ing in recipe.ingredients] if recipe.ingredients else []
    }
    return RecipePublic.model_validate(recipe_dict)


@router.get("/", response_model=Page)
async def list_recipes(params: PageParams = Depends(), session: AsyncSession = Depends(get_session)):
    base_q = select(Recipe).options(selectinload(Recipe.ingredients)).where(Recipe.is_deleted.is_(False)).order_by(Recipe.id)
    total = (await session.execute(select(func.count()).select_from(select(Recipe).where(Recipe.is_deleted.is_(False)).subquery()))).scalar_one()
    offset = (params.page - 1) * params.page_size
    result = await session.execute(base_q.offset(offset).limit(params.page_size))
    items = []
    for obj in result.scalars().unique().all():
        recipe_dict = {
            "id": obj.id,
            "title": obj.title,
            "description": obj.description,
            "category": obj.category,
            "owner_id": obj.owner_id,
            "ingredients": [{"id": ing.id, "name": ing.name} for ing in obj.ingredients] if obj.ingredients else []
        }
        items.append(RecipePublic.model_validate(recipe_dict))
    return Page(items=items, total=total, page=params.page, page_size=params.page_size)


@router.get("/{recipe_id}", response_model=RecipePublic)
async def get_recipe(recipe_id: int, session: AsyncSession = Depends(get_session)):
    result = await session.execute(
        select(Recipe).options(selectinload(Recipe.ingredients)).where(Recipe.id == recipe_id, Recipe.is_deleted.is_(False))
    )
    recipe = result.scalar_one_or_none()
    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    recipe_dict = {
        "id": recipe.id,
        "title": recipe.title,
        "description": recipe.description,
        "category": recipe.category,
        "owner_id": recipe.owner_id,
        "ingredients": [{"id": ing.id, "name": ing.name} for ing in recipe.ingredients] if recipe.ingredients else []
    }
    return RecipePublic.model_validate(recipe_dict)


@router.put("/{recipe_id}", response_model=RecipePublic)
async def update_recipe(recipe_id: int, payload: RecipeUpdate, current_user: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    result = await session.execute(
        select(Recipe).options(selectinload(Recipe.ingredients)).where(Recipe.id == recipe_id, Recipe.is_deleted.is_(False))
    )
    recipe = result.scalar_one_or_none()
    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    ensure_owner(recipe.owner_id, current_user)

    if payload.title is not None:
        recipe.title = payload.title
    if payload.description is not None:
        recipe.description = payload.description
    if payload.category is not None:
        recipe.category = payload.category
    if payload.ingredient_ids is not None:
        result = await session.execute(select(Ingredient).where(Ingredient.id.in_(payload.ingredient_ids), Ingredient.is_deleted.is_(False)))
        recipe.ingredients = result.scalars().all()

    await session.commit()
    await session.refresh(recipe, ["ingredients"])
    recipe_dict = {
        "id": recipe.id,
        "title": recipe.title,
        "description": recipe.description,
        "category": recipe.category,
        "owner_id": recipe.owner_id,
        "ingredients": [{"id": ing.id, "name": ing.name} for ing in recipe.ingredients] if recipe.ingredients else []
    }
    return RecipePublic.model_validate(recipe_dict)


@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_recipe(recipe_id: int, current_user: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Recipe).where(Recipe.id == recipe_id, Recipe.is_deleted.is_(False)))
    recipe = result.scalar_one_or_none()
    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    ensure_owner(recipe.owner_id, current_user)
    recipe.soft_delete()
    await session.commit()
    return None
