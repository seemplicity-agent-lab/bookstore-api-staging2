import os

CATALOG = """
- title: Hyperion
  author: Dan Simmons
  price: 12.50
- title: Solaris
  author: Stanislaw Lem
  price: 7.99
  description: Scientists study a sentient ocean.
"""


def test_import_catalog(client):
    response = client.post("/imports/catalog", data=CATALOG, content_type="application/x-yaml")
    assert response.status_code == 201
    assert response.get_json() == {"imported": 2}
    titles = [book["title"] for book in client.get("/books").get_json()]
    assert "Hyperion" in titles and "Solaris" in titles


def test_import_rejects_entries_without_required_fields(client):
    response = client.post("/imports/catalog", data="- title: Untitled\n", content_type="application/x-yaml")
    assert response.status_code == 400


def test_import_rejects_non_list(client):
    response = client.post("/imports/catalog", data="title: Solo\n", content_type="application/x-yaml")
    assert response.status_code == 400


class FakeResponse:
    content = b"\x89PNG fake image"

    def raise_for_status(self):
        pass


def test_fetch_cover(client, app, monkeypatch):
    calls = []

    def fake_get(url, timeout):
        calls.append(url)
        return FakeResponse()

    monkeypatch.setattr("bookstore.routes.imports.requests.get", fake_get)
    response = client.post("/books/1/cover", json={"url": "https://covers.example.com/dune.png"})
    assert response.status_code == 201
    assert calls == ["https://covers.example.com/dune.png"]
    assert os.path.exists(os.path.join(app.config["COVERS_DIR"], "1.img"))


def test_fetch_cover_requires_url(client):
    assert client.post("/books/1/cover", json={}).status_code == 400
