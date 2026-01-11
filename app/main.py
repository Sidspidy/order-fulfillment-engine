from fastapi import FastAPI
from app.database import engine
from app import models
from app.routes.orders import router as order_router

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(order_router)
