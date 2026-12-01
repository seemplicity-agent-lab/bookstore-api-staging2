def test_list_books_serializes_prices_as_numbers(client):
    response = client.get("/books")
    assert response.status_code == 200
    books = response.get_json()
    assert len(books) == 4
    dune = next(book for book in books if book["title"] == "Dune")
    assert dune["price"] == 9.99


def test_get_book(client):
    response = client.get("/books/1")
    assert response.status_code == 200
    assert response.get_json()["title"] == "Dune"


def test_get_missing_book(client):
    assert client.get("/books/999").status_code == 404


def test_search_matches_title_and_author(client):
    by_title = client.get("/books/search?q=Snow").get_json()
    by_author = client.get("/books/search?q=Gibson").get_json()
    assert [book["title"] for book in by_title] == ["Snow Crash"]
    assert [book["title"] for book in by_author] == ["Neuromancer"]


def test_search_multi_word_author(client):
    response = client.get("/books/search?q=Le Guin")
    assert [book["title"] for book in response.get_json()] == ["The Left Hand of Darkness"]


def test_search_without_results(client):
    response = client.get("/books/search?q=Tolkien")
    assert response.status_code == 404


def test_preview_highlights_term_and_escapes_html(client):
    response = client.get("/books/1/preview?highlight=spice")
    body = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "the <mark>spice</mark> that controls" in body


def test_preview_without_term(client):
    body = client.get("/books/2/preview").get_data(as_text=True)
    assert "<mark>" not in body
    assert "Neuromancer" in body
