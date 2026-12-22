from fastapi import APIRouter

from app.routers.deps import LegalServiceDep
from app.schemas.legal import LegalDocumentOut, LegalSlug, Locale

router = APIRouter(prefix="/api/legal", tags=["legal"])


@router.get("/{slug}/{locale}", summary="The terms of use, the privacy policy or the contact page (no login needed)")
async def read_document(slug: LegalSlug, locale: Locale, service: LegalServiceDep) -> LegalDocumentOut:
    return LegalDocumentOut.model_validate(await service.get(slug, locale))
