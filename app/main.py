from fastapi import FastAPI
from app.routers import beverages

app = FastAPI(title="Decorator - Beverages API", version="0.1")

app.include_router(beverages.router, prefix="/beverages", tags=["beverages"])

@app.get('/')
def root():
    return {"message":"Decorator - Beverages API alive"}
