from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/")
def list_products_stub():
    """Заглушка: список товаров каталога."""
    return {"items": [], "total": 0}


@router.get("/{product_id}")
def get_product_stub(product_id: int):
    """Заглушка: карточка товара."""
    return {"id": product_id, "detail": "not implemented"}
