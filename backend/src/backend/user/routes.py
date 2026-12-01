from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database import get_db
from backend.user.schemas import RegisterSchema, UserResponseSchema,LoginSchema, TokenSchema
from backend.user.controller import login_user,register_user
from backend.user.security import get_current_user
from backend.user.model import User

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponseSchema,
    status_code=201,
)
async def register(
    user_data: RegisterSchema,
    db: AsyncSession = Depends(get_db),
):
    return await register_user(user_data, db)


@router.post("/login", response_model=TokenSchema)
async def login(
    login_data: LoginSchema,
    db: AsyncSession = Depends(get_db),
):
    return await login_user(login_data, db)

@router.get("/me", response_model=UserResponseSchema)
async def get_me(
    current_user: User = Depends(get_current_user),
):
    return current_user