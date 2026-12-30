from datetime import datetime, timezone
from sqlalchemy.orm import Mapped, mapped_column
from app.db.database import Base

def now():
    return datetime.now(timezone.utc)

class Consent(Base):
    __tablename__ = "consents"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[str] = mapped_column(index=True)
    purpose: Mapped[str]
    granted: Mapped[bool]
    created_at: Mapped[datetime] = mapped_column(default=now)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[str] = mapped_column(index=True)
    pii_types: Mapped[str]      # e.g. "PAN,UPI", never the real values
    destination: Mapped[str]    # e.g. "gemini"
    purpose: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(default=now)