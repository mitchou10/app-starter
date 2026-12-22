from fastapi import APIRouter, Depends

from app.auth.deps import require_admin
from app.routers.deps import ActorDep, LegalServiceDep
from app.schemas.legal import LegalDocumentIn, LegalDocumentOut, LegalSlug, Locale

router = APIRouter(prefix="/api/admin/legal", tags=["admin"], dependencies=[Depends(require_admin)])


@router.put("/{slug}/{locale}", summary="Rewrite a legal page in one language")
async def update_document(
    slug: LegalSlug, locale: Locale, data: LegalDocumentIn, actor: ActorDep, service: LegalServiceDep
) -> LegalDocumentOut:
    return LegalDocumentOut.model_validate(await service.update(actor, slug, locale, data.title, data.content))
