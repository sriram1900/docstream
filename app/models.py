import uuid
from datetime import datetime
from sqlalchemy import (
    String, Uuid, Text, BigInteger,
    DateTime, func, CheckConstraint
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
class Base(DeclarativeBase):
    pass
class Document(Base):
    __tablename__ = "documents"
    __table_args__ = (
    CheckConstraint("size_bytes > 0", name="positive_size"),
    CheckConstraint(
        "status IN ('STORED', 'QUEUED', 'PROCESSING', 'READY', 'FAILED')",
        name="valid_status"
    )
)
    
    id: Mapped[uuid.UUID]=mapped_column(
        Uuid,
        primary_key=True
    )
    original_filename: Mapped[str] = mapped_column(
    String(255),
    nullable=False
)
    storage_path: Mapped[str] = mapped_column(
    Text,
    nullable=False,
    unique=True
)
    content_type: Mapped[str] = mapped_column(
    String(100),
    nullable=False
)
    size_bytes: Mapped[int] = mapped_column(
    BigInteger,
    nullable=False
)
    status: Mapped[str] = mapped_column(
    String(20),
    nullable=False
)
    
    created_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
    nullable=False
)
    