import uuid
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import String, Uuid
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
class Base(DeclarativeBase):
    pass
class Document(Base):
    __tablename__ = "documents"
    id: Mapped[uuid.UUID]=mapped_column(
        Uuid,
        primary_key=True
    )
    original_filename: Mapped[String]=mapped_column(
        String,
        nullable=False
    )