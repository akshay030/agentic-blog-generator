from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database import get_db
from backend.user.model import User
from backend.user.security import get_current_user
from backend.blog.controller import (
    create_blog,
    get_all_blogs,
    get_blog_by_id,
    delete_blog,
    generate_blog
)

from backend.blog.schemas import (
    BlogCreateSchema,
    BlogResponseSchema,
    BlogGenerateSchema
)


router = APIRouter(
    prefix="/blogs",
    tags=["Blogs"],
)


@router.post(
    "",
    response_model=BlogResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
async def create_blog_route(
    blog_data: BlogCreateSchema,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_blog(
        db,
        blog_data,
        current_user,
    )

@router.get(
    "",
    response_model=list[BlogResponseSchema],
)
async def get_all_blogs_route(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_all_blogs(db, current_user)


@router.get(
    "/{blog_id}",
    response_model=BlogResponseSchema,
)
@router.get(
    "/{blog_id}",
    response_model=BlogResponseSchema,
)
async def get_blog_route(
    blog_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    blog = await get_blog_by_id(
        db,
        blog_id,
        current_user,
    )

    if blog is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Blog not found",
        )

    return blog


@router.delete(
    "/{blog_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_blog_route(
    blog_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    blog = await delete_blog(
        db,
        blog_id,
        current_user,
    )

    if blog is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Blog not found",
        )


@router.post("/generate", response_model=BlogResponseSchema)
async def generate_blog_route(
    blog_data: BlogGenerateSchema,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await generate_blog(
        blog_data.topic,
        db,
        current_user,
    )