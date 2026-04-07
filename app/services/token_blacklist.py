from sqlalchemy import select,insert
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from app.models.models import TokenBlacklist

async def add_token_blacklist(jti: str, expires_at: datetime, db: AsyncSession):
    stmt = insert(TokenBlacklist).values(jti=jti, expires_at=expires_at)
    await db.execute(stmt)
    await db.commit()

async def is_token_blacklisted(jti: str, db: AsyncSession) -> bool:
    stmt = select(TokenBlacklist).where(TokenBlacklist.jti == jti)
    result = await db.execute(stmt)
    return result.scalar_one_or_none() is not None
