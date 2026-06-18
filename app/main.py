from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.models.notification import Notification
from app.routes.notification import router as notification_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Notification Center API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(notification_router)


@app.get("/")
def home():
    return {
        "message": "Notification Center API is Running!"
    }