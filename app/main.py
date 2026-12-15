from fastapi import FastAPI
from app.core.logging import setup_logging

setup_logging()

app = FastAPI()
app.middleware("http")()
@app.get("/")
def health() -> dict:
    return {"message": "hello world"}