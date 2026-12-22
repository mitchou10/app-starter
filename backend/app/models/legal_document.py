from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class LegalDocument(Base):
    """A page of the footer (terms, privacy, contact) in one language: one row each, edited by the admins."""

    __tablename__ = "legal_documents"
    __table_args__ = (
        CheckConstraint("slug IN ('terms', 'privacy', 'contact')", name="slug"),
        CheckConstraint("locale IN ('en', 'fr')", name="locale"),
    )

    slug: Mapped[str] = mapped_column(String(20), primary_key=True)
    locale: Mapped[str] = mapped_column(String(5), primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    # Markdown.
    content: Mapped[str] = mapped_column(Text)
    # Who changed it last (the `sub` claim and the name they had). None for the text shipped with the app.
    updated_by: Mapped[str | None] = mapped_column(String(255))
    updated_by_username: Mapped[str | None] = mapped_column(String(255))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
