from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.blog.model import Blog
from backend.blog.schemas import BlogCreateSchema
from backend.ai.run import run

async def create_blog(
    db: AsyncSession,
    blog_data: BlogCreateSchema,
):
    blog = Blog(
        topic=blog_data.topic,
        content=blog_data.content,
        citations=[
            citation.model_dump()
            for citation in blog_data.citations
        ],
    )

    db.add(blog)

    await db.commit()
    await db.refresh(blog)

    return blog


async def get_all_blogs(db: AsyncSession):
    result = await db.execute(
        select(Blog).order_by(Blog.created_at.desc())
    )

    return result.scalars().all()


async def get_blog_by_id(
    db: AsyncSession,
    blog_id: UUID,
):
    result = await db.execute(
        select(Blog).where(Blog.id == blog_id)
    )

    return result.scalar_one_or_none()


async def delete_blog(
    db: AsyncSession,
    blog_id: UUID,
):
    blog = await get_blog_by_id(db, blog_id)

    if blog is None:
        return None

    await db.delete(blog)
    await db.commit()

    return blog

async def generate_blog(topic: str, db):
    out = run(topic)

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
    )

    db.add(blog)
    await db.commit()
    await db.refresh(blog)

    return blog