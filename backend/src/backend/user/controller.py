from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from backend.user.model import User

from backend.user.security import hash_password, verify_password, create_access_token
from backend.user.schemas import RegisterSchema, UserResponseSchema, TokenSchema, LoginSchema

async def register_user(
    user_data: RegisterSchema,
    db: AsyncSession,
) -> UserResponseSchema:

    # Check if email already exists
    email_result = await db.execute(
        select(User).where(User.email == user_data.email)
    )
    existing_email = email_result.scalar_one_or_none()

    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    # Check if username already exists
    username_result = await db.execute(
        select(User).where(User.username == user_data.username)
    )
    existing_username = username_result.scalar_one_or_none()

    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already taken",
        )

    # Hash password
    hashed_password = hash_password(user_data.password)

    # Create user
    new_user = User(
        name=user_data.name,
        username=user_data.username,
        email=user_data.email,
        hash_password=hashed_password,
    )

    db.add(new_user)

    try:
        await db.commit()
        await db.refresh(new_user)

    except Exception:
        await db.rollback()
        raise

    return UserResponseSchema.model_validate(new_user)


async def login_user(
    login_data: LoginSchema,
    db: AsyncSession,
) -> TokenSchema:
    result = await db.execute(
        select(User).where(User.email == login_data.email)
    )
    user = result.scalar_one_or_none()

    if not user or not verify_password(
        login_data.password,
        user.hash_password,
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(user.id)

    return TokenSchema(
        access_token=access_token,
        token_type="bearer",
    )