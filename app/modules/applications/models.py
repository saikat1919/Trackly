import uuid
import enum
from typing import TYPE_CHECKING
from datetime import date, datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Date, func, Text, Enum, DateTime
from app.db.base import Base, TimeStampMixin

if TYPE_CHECKING:
    from app.modules.users.models import User

class ApplicationStatus(str, enum.Enum):
    APPLIED = 'applied'
    ASSESSMENT = 'assessment'
    INTERVIEW = 'interview'
    OFFER = 'offer'
    ACCEPTED = 'accepted'
    REJECTED = 'rejected'
    WITHDRAWN = 'withdrawn'

class ApplicationEventType(str, enum.Enum):
    SUBMITTED = "submitted"
    ACKNOWLEDGED = "acknowledged"
    ASSESSMENT = "assessment"
    INTERVIEW = "interview"
    OFFER_RECEIVED = "offer_received"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"
    FOLLOW_UP = "follow_up"
    OTHER = "other"

class EventSource(str, enum.Enum):
    MANUAL = "manual"
    EMAIL = "email"
    SYSTEM = "system"


def _enum_type(enum_class: type[enum.Enum], name: str) -> Enum:
    return Enum(
        enum_class,
        name=name,
        native_enum=False,
        length=20,
        create_constraint=True,
        validate_strings=True,
        values_callable=lambda members: [m.value for m in members]
    )

class Application(Base, TimeStampMixin):
    __tablename__ = 'applications'

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), index=True)
    company: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(255))
    current_status: Mapped[ApplicationStatus] = mapped_column(
        _enum_type(ApplicationStatus, "valid_status"),
        default=ApplicationStatus.APPLIED,
        server_default=ApplicationStatus.APPLIED,
        index=True
    )
    applied_date: Mapped[date | None] = mapped_column(Date, server_default=func.current_date())
    job_reference: Mapped[str | None] = mapped_column(String(255), nullable=True)
    job_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    user: Mapped["User"] = relationship(back_populates="applications")
    events: Mapped[list["ApplicationEvent"]] = relationship(
        back_populates="application",
        cascade="save-update, merge, delete, delete-orphan",
        passive_deletes=True,
        order_by="ApplicationEvent.event_date",
    )


class ApplicationEvent(Base, TimeStampMixin):
    __tablename__ = 'application_events'

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    application_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("applications.id", ondelete="CASCADE"), index=True)
    event_type: Mapped[ApplicationEventType] = mapped_column(
        _enum_type(ApplicationEventType, "valid_event_type")
    )
    event_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    source: Mapped[EventSource] = mapped_column(
        _enum_type(EventSource, "valid_source"),
        default=EventSource.MANUAL
    )
    application: Mapped["Application"] = relationship(
        back_populates="events"
    )