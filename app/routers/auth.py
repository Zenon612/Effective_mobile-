from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies.get_db import get_db
from app.schemas.auth import UserOut, UserRegister, UserLogin, TokenResponse
from app.services.auth import reg_user, user_login

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

@router.post("/register",
        response_model=UserOut,
        status_code=status.HTTP_201_CREATED,)

async def register(payload: UserRegister, db: AsyncSession = Depends(get_db)):
    result = await reg_user(db, payload)
    return result

@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,)
async def login(payload: UserLogin, db: AsyncSession = Depends(get_db)):

    result = await user_login(db, payload)
    return result