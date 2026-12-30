from datetime import timedelta
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import AuditLog, Consent, now

router = APIRouter()

@router.delete("/user/{user_id}/erase")
def erase(user_id: str, db: Session = Depends(get_db)):
    db.add(Consent(user_id=user_id, purpose="chat", granted=False))
    logs = db.query(AuditLog).filter(AuditLog.user_id == user_id)
    cutoff = now() - timedelta(days=365)
    deleted = logs.filter(AuditLog.created_at < cutoff).delete()
    retained = logs.count()
    db.commit()
    return {"consent_withdrawn": True, "logs_deleted": deleted,
            "logs_retained": retained}