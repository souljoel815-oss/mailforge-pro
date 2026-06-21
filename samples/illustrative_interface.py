"""
Illustrative interface excerpt — MailForge Pro.

Representative data-model shape only (SQLAlchemy). The SMTP engine internals,
deliverability heuristics, and GUI are private and NOT included here.
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import ForeignKey, String, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Contact(Base):
    __tablename__ = "contacts"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    name: Mapped[str | None] = mapped_column(String(200))
    group: Mapped[str | None] = mapped_column(String(100), index=True)
    engagement_score: Mapped[float] = mapped_column(default=0.0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Campaign(Base):
    __tablename__ = "campaigns"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    subject: Mapped[str] = mapped_column(String(300))
    status: Mapped[str] = mapped_column(String(20), default="draft")  # draft|scheduled|sent
    scheduled_for: Mapped[datetime | None] = mapped_column(DateTime)
    sends: Mapped[list["Send"]] = relationship(back_populates="campaign")


class Send(Base):
    __tablename__ = "sends"

    id: Mapped[int] = mapped_column(primary_key=True)
    campaign_id: Mapped[int] = mapped_column(ForeignKey("campaigns.id"))
    contact_id: Mapped[int] = mapped_column(ForeignKey("contacts.id"))
    status: Mapped[str] = mapped_column(String(20), default="queued")  # queued|sent|bounced
    campaign: Mapped["Campaign"] = relationship(back_populates="sends")
