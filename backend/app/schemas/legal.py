from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, StringConstraints

LegalSlug = Literal["terms", "privacy", "contact"]
Locale = Literal["en", "fr"]


class LegalDocumentOut(BaseModel):
    """Public: it does not say who wrote it."""

    model_config = ConfigDict(from_attributes=True)

    slug: LegalSlug
    locale: Locale
    title: str
    content: str
    updated_at: datetime


class LegalDocumentIn(BaseModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]
    content: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100_000)]
