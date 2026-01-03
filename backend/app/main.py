from fastapi import FastAPI
from app.api import ipo

app = FastAPI(title="IPO Intelligence Platform")

app.include_router(ipo.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "IPO Intelligence Platform API"}
