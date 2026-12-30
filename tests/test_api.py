from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.db.database import Base
from app.db.models import AuditLog

def test_audit_log_is_saved():
    engine = create_engine("sqlite://")  # temporary, in memory
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        db.add(AuditLog(user_id="u1", pii_types="PAN",
                        destination="gemini", purpose="chat"))
        db.commit()
        assert db.query(AuditLog).one().pii_types == "PAN"