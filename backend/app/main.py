"""FastAPI application entry point."""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401  (registers models with Base)
from app.database import Base, engine



@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Event Ticket Booking API", lifespan=lifespan)


@app.get("/api/health")
def health():
    return {"status": "ok"}
