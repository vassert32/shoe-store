from fastapi import FastAPI

from app.api import auth, products

app = FastAPI(title="Shoe Store API", version="0.1.0")
app.include_router(auth.router)
app.include_router(products.router)


@app.get("/health")
def health():
    return {"status": "ok"}
