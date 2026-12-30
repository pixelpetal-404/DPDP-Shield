from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import Consent

router = APIRouter()

class ConsentIn(BaseModel):
    user_id: str
    granted: bool

@router.post("/consent")
def set_consent(body: ConsentIn, db: Session = Depends(get_db)):
    db.add(Consent(user_id=body.user_id, purpose="chat", granted=body.granted))
    db.commit()
    return {"saved": True}