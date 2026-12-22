"""create legal documents

Revision ID: a1f4c9d2e7b3
Revises: c83b3b37ca24
Create Date: 2026-12-22 10:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "a1f4c9d2e7b3"
down_revision: str | None = "c83b3b37ca24"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

# Starting points, not legal advice: an admin completes what is between brackets from the app.
TERMS_FR = """## Objet

Les présentes conditions encadrent l'utilisation de l'application, éditée par [nom de l'éditeur, adresse, contact].

## Compte

L'accès à certaines pages demande un compte. Vous êtes responsable de l'usage qui en est fait.

## Utilisation autorisée

Vous vous engagez à ne pas perturber le service et à ne pas y publier de contenu illicite.

## Responsabilité

[Limites de responsabilité de l'éditeur.]

## Droit applicable

[Droit applicable et tribunaux compétents.]"""

TERMS_EN = """## Purpose

These terms govern the use of the application, published by [name of the publisher, address, contact].

## Account

Some pages need an account. You are responsible for what is done with yours.

## Acceptable use

You agree not to disrupt the service and not to publish unlawful content.

## Liability

[Limits of the publisher's liability.]

## Governing law

[Governing law and competent courts.]"""

PRIVACY_FR = """## Responsable du traitement

[Nom, adresse et contact du responsable du traitement.]

## Données collectées

- Identité fournie par le service de connexion (identifiant, nom, adresse e-mail)
- Photo de profil, si vous en ajoutez une
- Retours et captures d'écran que vous envoyez

## Finalités et base légale

[Pourquoi ces données sont traitées, et sur quelle base.]

## Cookies

L'application utilise des cookies de connexion, nécessaires à son fonctionnement.

## Durée de conservation

[Durées de conservation.]

## Vos droits

Vous pouvez demander l'accès, la rectification ou la suppression de vos données à [contact]."""

PRIVACY_EN = """## Data controller

[Name, address and contact of the data controller.]

## Data collected

- Identity given by the sign-in service (identifier, name, email address)
- Profile photo, if you add one
- Feedback and screenshots you send

## Purposes and legal basis

[Why this data is processed, and on what basis.]

## Cookies

The application uses sign-in cookies, needed for it to work.

## Retention

[Retention periods.]

## Your rights

You can ask to access, correct or delete your data at [contact]."""


def upgrade() -> None:
    documents = op.create_table(
        "legal_documents",
        sa.Column("slug", sa.String(length=20), nullable=False),
        sa.Column("locale", sa.String(length=5), nullable=False),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("updated_by", sa.String(length=255), nullable=True),
        sa.Column("updated_by_username", sa.String(length=255), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.CheckConstraint("slug IN ('terms', 'privacy')", name=op.f("ck_legal_documents_slug")),
        sa.CheckConstraint("locale IN ('en', 'fr')", name=op.f("ck_legal_documents_locale")),
        sa.PrimaryKeyConstraint("slug", "locale", name=op.f("pk_legal_documents")),
    )
    op.bulk_insert(
        documents,
        [
            {"slug": "terms", "locale": "fr", "title": "Conditions générales d'utilisation", "content": TERMS_FR},
            {"slug": "terms", "locale": "en", "title": "Terms and conditions", "content": TERMS_EN},
            {"slug": "privacy", "locale": "fr", "title": "Politique de confidentialité", "content": PRIVACY_FR},
            {"slug": "privacy", "locale": "en", "title": "Privacy policy", "content": PRIVACY_EN},
        ],
    )


def downgrade() -> None:
    op.drop_table("legal_documents")
