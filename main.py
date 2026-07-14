from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import init_db, close_db
from car_router import router as car_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await close_db()


app = FastAPI(
    title="Rent A Car Application",
    lifespan=lifespan
)

app.include_router(car_router)

@app.get("/health")
async def health_endpoint():
    return {"status" : "Healthy"}