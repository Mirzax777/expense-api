from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.db.database import Base, engine
from app.models import user


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Expense API", lifespan=lifespan)


@app.get("/health")
def root():
    return {"status": "OK"}
