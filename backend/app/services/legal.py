from datetime import UTC, datetime

from app.models import LegalDocument
from app.repositories.legal_documents import LegalDocumentRepository
from app.services.actor import Actor
from app.services.errors import LegalDocumentNotFound


class LegalService:
    """Read and rewrite the legal pages. They all exist from the start (the migration): nothing is added or removed."""

    def __init__(self, repository: LegalDocumentRepository) -> None:
        self._repository = repository

    async def get(self, slug: str, locale: str) -> LegalDocument:
        document = await self._repository.get(slug, locale)
        if document is None:
            raise LegalDocumentNotFound
        return document

    async def update(self, actor: Actor, slug: str, locale: str, title: str, content: str) -> LegalDocument:
        document = await self.get(slug, locale)
        document.title = title
        document.content = content
        document.updated_by = actor.user_id
        document.updated_by_username = actor.username
        document.updated_at = datetime.now(UTC)
        await self._repository.commit()
        return document
