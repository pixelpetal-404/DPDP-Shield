from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import AuditLog, Consent
from app.llm.gateway import ask_llm
from app.pii.masker import mask, unmask

router = APIRouter()

class ChatIn(BaseModel):
    user_id: str
    message: str

@router.post("/chat")
def chat(body: ChatIn, db: Session = Depends(get_db)):
    consent = (db.query(Consent).filter_by(user_id=body.user_id, purpose="chat")
               .order_by(Consent.id.desc()).first())
    if not consent or not consent.granted:
        raise HTTPException(403, "Consent not given")
    masked, mapping = mask(body.message)
    types = sorted({p[1:].rsplit("_", 1)[0] for p in mapping})
    db.add(AuditLog(user_id=body.user_id, pii_types=",".join(types),
                    destination="fake-llm", purpose="chat"))
    db.commit()
    reply = ask_llm(masked)
    return {"sent_to_llm": masked, "reply": unmask(reply, mapping)}