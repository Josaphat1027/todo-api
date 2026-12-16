from fastapi import FastAPI
from app.core.logging import setup_logging
from app.core.middleware import execution_time_middleware
from app.core.handler import register_handler
from app.routes.routes import router
from app.database import centralize_models

setup_logging()

app = FastAPI()
app.middleware("http")(execution_time_middleware)
register_handler(app)
app.include_router(router)

@app.get("/")
def health() -> dict:
    return {"message": "hello world"}