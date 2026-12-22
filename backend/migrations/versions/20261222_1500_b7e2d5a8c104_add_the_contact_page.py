"""add the contact page

Revision ID: b7e2d5a8c104
Revises: a1f4c9d2e7b3
Create Date: 2026-12-22 15:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "b7e2d5a8c104"
down_revision: str | None = "a1f4c9d2e7b3"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

documents = sa.table(
    "legal_documents",
    sa.column("slug", sa.String()),
    sa.column("locale", sa.String()),
    sa.column("title", sa.String()),
    sa.column("content", sa.Text()),
)

CONTACT_FR = """Une question, une demande sur vos données ?

- E-mail : [adresse e-mail]
- Adresse : [adresse postale]"""

CONTACT_EN = """A question, or a request about your data?

- Email: [email address]
- Address: [postal address]"""


def _allow(slugs: str) -> None:
    op.drop_constraint(op.f("ck_legal_documents_slug"), "legal_documents", type_="check")
    op.create_check_constraint(op.f("ck_legal_documents_slug"), "legal_documents", f"slug IN ({slugs})")


def upgrade() -> None:
    _allow("'terms', 'privacy', 'contact'")
    op.bulk_insert(
        documents,
        [
            {"slug": "contact", "locale": "fr", "title": "Contact", "content": CONTACT_FR},
            {"slug": "contact", "locale": "en", "title": "Contact", "content": CONTACT_EN},
        ],
    )


def downgrade() -> None:
    op.execute(documents.delete().where(documents.c.slug == "contact"))
    _allow("'terms', 'privacy'")
