from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.core.config import settings
from app.dependencies.get_db import get_db
from app.dependencies.auth import get_current_user
from app.dependencies.auth import security
from app.models.models import User
from app.schemas.auth import UserRegister, UserOut, UserUpdate
from app.services.jwt_handler import decode_access_token
from app.services.token_blacklist import add_token_blacklist
from datetime import datetime

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

router = APIRouter()

@router.get("/me", response_model=UserOut)
async def get_profile(user: User = Depends(get_current_user)):
    return user

@router.patch("/me", response_model=UserUpdate)
async def update_user(
        payload: UserUpdate,
        user: User = Depends(get_current_user),
        db: AsyncSession =Depends(get_db)
):
    update_data = payload.model_dump(exclude_unset=True)

    stmt = update(User).where(User.id == user.id).values(**update_data)
    await db.execute(stmt)
    await db.commit()

    result = await db.execute(select(User).where(User.id == user.id))
    return result.scalar_one_or_none()

@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
        credentials: HTTPAuthorizationCredentials = Depends(oauth2_scheme),
        db: AsyncSession = Depends(get_db)
):
    token = credentials.credentials
    payload = decode_access_token(token)
    if payload and "jti" in payload and "exp" in payload:
        await add_token_blacklist(payload["jti"], payload["exp"], db)
    return None

@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_account(
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    stmt = update(User).where(User.id == user.id).values(is_active=False)
    await db.execute(stmt)
    await db.commit()

    return None