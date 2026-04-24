from fastapi import FastAPI

from app.api import admin, auth, cart, orders, products

app = FastAPI(title="Shoe Store API", version="0.1.0")
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(admin.router)


@app.get("/health")
def health():
    return {"status": "ok"}
