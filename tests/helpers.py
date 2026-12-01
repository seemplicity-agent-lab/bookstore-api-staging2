import hashlib


def legacy_password_hash(password):
    """Hash format of accounts imported from the legacy store."""
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def insert_user(app, username, password_hash):
    from bookstore.db import get_db

    with app.app_context():
        conn = get_db()
        conn.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
        conn.commit()
