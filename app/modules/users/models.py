import uuid
from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from app.db.base import Base, TimeStampMixin

if TYPE_CHECKING:
    from app.modules.applications.models import Application

class User(Base, TimeStampMixin):
    __tablename__ = 'users'

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    display_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    applications: Mapped[list["Application"]] = relationship(
        back_populates="user"
    )


