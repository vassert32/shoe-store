from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
def register_stub():
    """Заглушка: регистрация пользователя."""
    return {"detail": "not implemented"}


@router.post("/login")
def login_stub():
    """Заглушка: вход и выдача токена."""
    return {"detail": "not implemented"}
