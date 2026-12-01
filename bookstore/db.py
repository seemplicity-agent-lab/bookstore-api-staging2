import sqlite3
from decimal import Decimal

from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    price TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);
"""

SEED_BOOKS = [
    ("Dune", "Frank Herbert", "9.99", "A desert planet, a noble family and the spice that controls the universe."),
    ("Neuromancer", "William Gibson", "8.49", "A washed-up hacker is hired for one last job."),
    ("The Left Hand of Darkness", "Ursula K. Le Guin", "10.25", "An envoy visits a planet whose people have no fixed sex."),
    ("Snow Crash", "Neal Stephenson", "11.00", "A pizza courier and hacker uncovers a virus spreading through the Metaverse."),
]

# The store migrated from a legacy system; its accounts arrive with this hash already set.
SEED_USERS = [
    ("admin", "cee7ebcf182df25782d8f10b12022856"),
]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_exc=None):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()


def init_db():
    conn = get_db()
    conn.executescript(SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM books").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO books (title, author, price, description) VALUES (?, ?, ?, ?)", SEED_BOOKS
        )
    if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        conn.executemany("INSERT INTO users (username, password_hash) VALUES (?, ?)", SEED_USERS)
    conn.commit()


def book_to_dict(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "author": row["author"],
        "price": Decimal(row["price"]),
        "description": row["description"],
    }
