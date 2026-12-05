from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.database import engine, Base
from backend.blog.routes import router as blog_router
from fastapi.middleware.cors import CORSMiddleware
from backend.user.routes import router as auth_router
import os


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield


app = FastAPI(lifespan=lifespan)



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allows all headers
)

app.include_router(blog_router)
app.include_router(auth_router)
