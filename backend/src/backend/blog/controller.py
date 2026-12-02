from uuid import UUID
import asyncio

from fastapi import HTTPException, status

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.blog.model import Blog
from backend.blog.schemas import BlogCreateSchema
from backend.ai.run import run

async def create_blog(
    db: AsyncSession,
    blog_data: BlogCreateSchema,
    current_user,
):
    blog = Blog(
        topic=blog_data.topic,
        content=blog_data.content,
        citations=[
            citation.model_dump()
            for citation in blog_data.citations
        ],
        user_id=current_user.id,
    )

    db.add(blog)

    await db.commit()
    await db.refresh(blog)

    return blog


async def get_all_blogs(
    db: AsyncSession,
    current_user,
):
    result = await db.execute(
        select(Blog)
        .where(Blog.user_id == current_user.id)
        .order_by(Blog.created_at.desc())
    )

    return result.scalars().all()


async def get_blog_by_id(
    db: AsyncSession,
    blog_id: UUID,
    current_user,
):
    result = await db.execute(
        select(Blog).where(
            Blog.id == blog_id,
            Blog.user_id == current_user.id,
        )
    )

    return result.scalar_one_or_none()


async def delete_blog(
    db: AsyncSession,
    blog_id: UUID,
    current_user,
):
    blog = await get_blog_by_id(
        db,
        blog_id,
        current_user,
    )

    if blog is None:
        return None

    await db.delete(blog)
    await db.commit()

    return blog

async def generate_blog(
    topic: str,
    db: AsyncSession,
    current_user,
):
    try:
        out = await asyncio.to_thread(run, topic)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Blog generation failed",
        ) from exc

    citations = [
        {
            "title": item.title,
            "url": item.url,
            "source": item.source,
        }
        for item in out.get("evidence", [])
    ]

    blog = Blog(
        topic=topic,
        content=out.get("final", ""),
        citations=citations,
        user_id=current_user.id,
    )

    db.add(blog)

    await db.commit()
    await db.refresh(blog)

    return blog