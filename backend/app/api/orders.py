from fastapi import APIRouter

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/")
def create_order_stub():
    """Заглушка: оформление заказа."""
    return {"detail": "not implemented"}


@router.get("/")
def list_orders_stub():
    """Заглушка: история заказов пользователя."""
    return {"items": []}
