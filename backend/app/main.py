from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="OCR Validation API")

app.include_router(router)

@app.get("/")
def root():
    return {"status": "ok"}