from fastapi import Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies.get_db import get_db
from app.dependencies.auth import get_current_user
from app.services.acl import check_permission
from app.models.models import User

def require_permission(element_code: str, action: str):
    async def checker(
        request: Request,
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
    ):
        owner_id = request.path_params.get("id") or request.path_params.get("owner_id")
        if not owner_id:
            try:
                body = await request.json()
                owner_id = body.get("owner_id")
            except Exception:
                pass

        has_access = await check_permission(
            db, user, element_code, action, int(owner_id) if owner_id else None
        )
        if not has_access:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user
    return checker