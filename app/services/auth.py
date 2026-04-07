from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import User
from app.schemas.auth import UserRegister, UserLogin
from app.services.jwt_handler import create_access_token
from app.services.security import get_hashed_password
from app.services.security import verify_password

async def reg_user(db: AsyncSession, payload: UserRegister):
    result = await db.execute(
        select(User).where(User.email == payload.email)
    )
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Такой Email уже зарегистрирован")

    new_user = User(
        email=payload.email,
        hashed_password=get_hashed_password(payload.password),
        firstname=payload.firstname,
        lastname=payload.lastname,
        patronymic=payload.patronymic
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

async def user_login(db: AsyncSession, payload: UserLogin):
    result = await db.execute(
        select(User).where(User.email == payload.email)
    )
    user = result.scalar_one_or_none()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Неправильные логин или пароль",
        )
    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="Аккаунт неактивен"
        )

    token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}