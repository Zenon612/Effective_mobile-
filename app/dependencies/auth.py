from fastapi.security import OAuth2PasswordBearer
from fastapi import HTTPException, Depends, status, Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies.get_db import get_db
from app.models.models import User
from app.services.jwt_handler import decode_access_token
from app.services.token_blacklist import is_token_blacklisted

security = OAuth2PasswordBearer(tokenUrl="/api/auth/token")

async def get_current_user(
        token: str = Depends(security),
        db: AsyncSession = Depends(get_db)
) -> User:

    payload = decode_access_token(token)

    if not payload:
        raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Ошибка в токене",
        headers={"WWW-Authenticate": "Bearer"})

    jti = payload.get("jti")
    if jti and await is_token_blacklisted(jti):
        raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Этот токен аннулирован",
        headers={"WWW-Authenticate": "Bearer"}
        )

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Невалидные данные токена",
            headers={"WWW-Authenticate": "Bearer"}
        )
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalar_one_or_none()
    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Юзер неактивен или не существует",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return user