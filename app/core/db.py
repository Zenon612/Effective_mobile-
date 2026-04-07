from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings


class Base(DeclarativeBase):
    pass


engine = create_async_engine(
    url = settings.database_url,
    echo = True,
)

AsyncSessionLocal = sessionmaker(
    bind = engine,
    expire_on_commit = False,
    class_ = AsyncSession,
)