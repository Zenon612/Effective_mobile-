from fastapi import FastAPI
from app.core.config import settings
from app.routers.auth import router as auth_router
from app.routers.users import router as users_router
from app.routers.admin import router as admin_router
from app.routers.mock import router as mock_router

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
)

app.include_router(auth_router, prefix="/api")
app.include_router(users_router, prefix="/users")
app.include_router(admin_router, prefix="/admin")
app.include_router(mock_router, prefix="/mock")