from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import user_roles, BusinessElement, AccessRule, User


async def check_permission(
        db: AsyncSession,
        user: User,
        element_code: str,
        action: str,
        target_owner_id: int | None = None
) -> bool:
    roles_res = await db.execute(
        select(user_roles.c.role_id).where(user_roles.c.user_id == user.id)
    )
    role_ids = [row[0] for row in roles_res.all()]
    if not role_ids:
        return False

    elem_res = await db.execute(
        select(BusinessElement.id).where(BusinessElement.code == element_code)
    )
    elem_id = elem_res.scalar_one_or_none()
    if elem_id is None:
        return False

    rules_res = await db.execute(
        select(AccessRule).where(
            AccessRule.role_id.in_(role_ids),
            AccessRule.element_id == elem_id
        )
    )
    rules = rules_res.scalars().all()
    if not rules:
        return False

    is_own = target_owner_id is not None and target_owner_id == user.id

    for rule in rules:
        if action == "read":
            if rule.read_all or (rule.read and is_own): return True
        elif action == "create":
            if rule.create: return True
        elif action == "update":
            if rule.update_all or (rule.update and is_own): return True
        elif action == "delete":
            if rule.delete_all or (rule.delete and is_own): return True

    return False