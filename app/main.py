from fastapi import FastAPI

from app.database import engine
from app.database import Base

from app.routes import images
from app.routes import tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Image Processing API"
)

app.include_router(
    images.router,
    prefix="/images",
    tags=["Images"]
)

app.include_router(
    tasks.router,
    prefix="/tasks",
    tags=["Tasks"]
)