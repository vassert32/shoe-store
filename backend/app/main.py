from fastapi import FastAPI

app = FastAPI(title="Shoe Store API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}
