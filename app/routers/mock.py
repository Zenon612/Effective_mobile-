from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.dependencies.premissions import require_permission

router = APIRouter(prefix="/api/mock", tags=["mock"])

# Имитация БД
MOCK_ORDERS = [
    {"id": 1, "name": "Заказ A", "owner_id": 1, "status": "new"},
    {"id": 2, "name": "Заказ B", "owner_id": 5, "status": "done"},
]

class OrderSchema(BaseModel):
    id: int
    name: str
    owner_id: int
    status: str

@router.get("/orders", response_model=list[OrderSchema])
async def list_orders(user=Depends(require_permission("orders", "read"))):
    # Если дошли сюда → 403 уже отфильтрован зависимостью
    # Для демо возвращаем всё. В реальном проекте тут был бы фильтр по owner_id
    return MOCK_ORDERS

@router.get("/orders/{order_id}", response_model=OrderSchema)
async def get_order(order_id: int, user=Depends(require_permission("orders", "read"))):
    order = next((o for o in MOCK_ORDERS if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Not found")
    return order

@router.post("/orders", response_model=OrderSchema, status_code=201)
async def create_order(payload: OrderSchema, user=Depends(require_permission("orders", "create"))):
    new_order = payload.model_dump()
    new_order["owner_id"] = user.id  # Владелец = текущий юзер
    MOCK_ORDERS.append(new_order)
    return new_order

@router.delete("/orders/{order_id}", status_code=204)
async def delete_order(order_id: int, user=Depends(require_permission("orders", "delete"))):
    global MOCK_ORDERS
    MOCK_ORDERS = [o for o in MOCK_ORDERS if o["id"] != order_id]
    return None