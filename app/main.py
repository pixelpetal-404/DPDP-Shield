from fastapi import FastAPI
from app.api import chat, consent, erasure
from app.db import models
from app.db.database import Base, engine

Base.metadata.create_all(engine)
app = FastAPI(title="DPDP Shield")
app.include_router(consent.router)
app.include_router(chat.router)
app.include_router(erasure.router)