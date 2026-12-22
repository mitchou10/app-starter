import pytest

PUBLIC = "/api/legal/terms/fr"
ADMIN = "/api/admin/legal/terms/fr"
NEW = {"title": " Nos conditions ", "content": "## Objet\n\nTexte."}


@pytest.mark.parametrize("slug", ["terms", "privacy", "contact"])
@pytest.mark.parametrize("locale", ["en", "fr"])
async def test_every_page_exists_and_is_read_without_login(client, slug, locale) -> None:
    response = await client.get(f"/api/legal/{slug}/{locale}")
    assert response.status_code == 200
    assert set(response.json()) == {"slug", "locale", "title", "content", "updated_at"}
    assert response.json()["content"]


async def test_an_admin_rewrites_one_language_only(client, login) -> None:
    login("admin-1", "grace", admin=True)
    before = (await client.get("/api/legal/terms/en")).json()
    response = await client.put(ADMIN, json=NEW)
    assert response.status_code == 200
    saved = (await client.get(PUBLIC)).json()
    assert (saved["title"], saved["content"]) == ("Nos conditions", NEW["content"])
    assert (await client.get("/api/legal/terms/en")).json() == before


async def test_only_an_admin_writes(client, login) -> None:
    assert (await client.put(ADMIN, json=NEW)).status_code == 401
    login(admin=False)
    assert (await client.put(ADMIN, json=NEW)).status_code == 403


async def test_unknown_pages_and_empty_texts_are_refused(client, login) -> None:
    login(admin=True)
    assert (await client.get("/api/legal/cookies/fr")).status_code == 422
    assert (await client.get("/api/legal/terms/de")).status_code == 422
    assert (await client.put(ADMIN, json={"title": "  ", "content": "x"})).status_code == 422
    assert (await client.put(ADMIN, json={"title": "x", "content": " "})).status_code == 422
