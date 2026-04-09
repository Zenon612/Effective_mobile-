from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.dependencies.get_db import get_db
from app.dependencies.auth import get_current_user
from app.models.models import User, user_roles, Role, BusinessElement, AccessRule
from pydantic import BaseModel

router = APIRouter(prefix="/api/admin", tags=["admin"])


async def require_admin(
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Role)
        .join(user_roles, Role.id == user_roles.c.role_id)
        .where(user_roles.c.user_id == user.id)
    )
    roles = result.scalars().all()

    admin_role = next((r for r in roles if r.name == "admin"), None)

    if not admin_role:
        raise HTTPException(status_code=403, detail="Admin access required")

    return user

class RuleCreate(BaseModel):
    role_id: int
    element_id: int
    read: bool = True
    read_all: bool = False
    create: bool = True
    update: bool = True
    update_all: bool = False
    delete: bool = False
    delete_all: bool = False

@router.get("/rules", response_model=list[dict])
async def list_rules(admin=Depends(require_admin), db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(AccessRule))
    return [dict(r) for r in res.scalars().all()]

@router.post("/rules", status_code=201)
async def create_rule(payload: RuleCreate, admin=Depends(require_admin), db: AsyncSession = Depends(get_db)):
    new_rule = AccessRule(**payload.model_dump())
    db.add(new_rule)
    await db.commit()
    return {"status": "created"}