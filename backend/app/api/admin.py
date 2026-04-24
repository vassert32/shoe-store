from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/products")
def admin_list_products_stub():
    """Заглушка: список товаров для админки."""
    return {"items": []}


@router.patch("/orders/{order_id}/status")
def admin_order_status_stub(order_id: int):
    """Заглушка: смена статуса заказа."""
    return {"order_id": order_id, "detail": "not implemented"}
