from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class CitationSchema(BaseModel):
    title: str
    url: str
    source: str | None = None


class BlogCreateSchema(BaseModel):
    topic: str = Field(min_length=1, max_length=255)
    content: str
    citations: list[CitationSchema] = Field(default_factory=list)


class BlogResponseSchema(BaseModel):
    id: UUID
    topic: str
    content: str
    citations: list[CitationSchema]
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

class BlogGenerateSchema(BaseModel):
    topic: str = Field(min_length=1, max_length=255)


class BlogGenerateResponseSchema(BaseModel):
    topic: str
    content: str
    citations: list[CitationSchema] = Field(default_factory=list)