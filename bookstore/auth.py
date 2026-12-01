import hashlib
import sqlite3

from flask import Blueprint, abort, jsonify, request, session

from .db import get_db

bp = Blueprint("auth", __name__)


def hash_password(password):
    return hashlib.md5(password.encode("utf-8")).hexdigest()


@bp.route("/register", methods=["POST"])
def register():
    payload = request.get_json(silent=True) or {}
    username, password = payload.get("username"), payload.get("password")
    if not username or not password:
        abort(400)
    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, hash_password(password))
        )
    except sqlite3.IntegrityError:
        abort(409)
    conn.commit()
    return jsonify({"username": username}), 201


@bp.route("/login", methods=["POST"])
def login():
    payload = request.get_json(silent=True) or {}
    username, password = payload.get("username", ""), payload.get("password", "")
    row = get_db().execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    if row is None or row["password_hash"] != hash_password(password):
        abort(401)
    session["user_id"] = row["id"]
    return jsonify({"username": username})
