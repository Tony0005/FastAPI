from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.security import get_current_user
from app.db.session import get_session
from app.models.user import User
from app.schemas.user import UserPublic
from app.utils.pagination import PageParams, Page

router = APIRouter()


@router.get("/me", response_model=UserPublic)
async def me(current_user: User = Depends(get_current_user)):
    return current_user


@router.get("/", response_model=Page)
async def list_chefs(params: PageParams = Depends(), session: AsyncSession = Depends(get_session)):
    query = select(User).where(User.is_deleted.is_(False)).order_by(User.id)
    total = (await session.execute(select(func.count()).select_from(select(User).where(User.is_deleted.is_(False)).subquery()))).scalar_one()
    offset = (params.page - 1) * params.page_size
    result = await session.execute(query.offset(offset).limit(params.page_size))
    items = [UserPublic.model_validate(obj) for obj in result.scalars().all()]
    return Page(items=items, total=total, page=params.page, page_size=params.page_size)
