from fastapi import APIRouter

router = APIRouter(prefix="/cart", tags=["cart"])


@router.get("/")
def get_cart_stub():
    """Заглушка: текущая корзина пользователя."""
    return {"items": []}


@router.post("/items")
def add_item_stub():
    """Заглушка: добавить позицию в корзину."""
    return {"detail": "not implemented"}
