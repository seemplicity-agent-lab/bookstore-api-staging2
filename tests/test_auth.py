from tests.helpers import insert_user, legacy_password_hash


def test_register_and_login(client):
    assert client.post("/register", json={"username": "reader", "password": "s3cret-pass"}).status_code == 201
    response = client.post("/login", json={"username": "reader", "password": "s3cret-pass"})
    assert response.status_code == 200


def test_register_duplicate_username(client):
    client.post("/register", json={"username": "reader", "password": "one"})
    assert client.post("/register", json={"username": "reader", "password": "two"}).status_code == 409


def test_login_wrong_password(client):
    client.post("/register", json={"username": "reader", "password": "right"})
    assert client.post("/login", json={"username": "reader", "password": "wrong"}).status_code == 401


def test_seeded_admin_can_log_in(client):
    response = client.post("/login", json={"username": "admin", "password": "bookstore-admin"})
    assert response.status_code == 200


def test_imported_legacy_account_can_log_in(client, app):
    client.get("/books")
    insert_user(app, "legacy-reader", legacy_password_hash("old-password"))
    response = client.post("/login", json={"username": "legacy-reader", "password": "old-password"})
    assert response.status_code == 200
