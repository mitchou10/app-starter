from app.models import LegalDocument
from app.repositories.base import Repository


class LegalDocumentRepository(Repository):
    async def get(self, slug: str, locale: str) -> LegalDocument | None:
        return await self._db.get(LegalDocument, (slug, locale))
