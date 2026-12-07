from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import mapped_column,Mapped, relationship
from app.database.connection import Base

if TYPE_CHECKING:
    from app.models.document import Document

class User(Base):
    __tablename__="users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column( DateTime(timezone=True), server_default=func.now() )

    documents: Mapped[list["Document"]] = relationship( back_populates="owner", cascade="all, delete-orphan")