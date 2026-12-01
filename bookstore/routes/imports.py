import os

import requests
import yaml
from flask import Blueprint, abort, current_app, jsonify, request

from ..db import get_db

bp = Blueprint("imports", __name__)

REQUIRED_FIELDS = ("title", "author", "price")


@bp.route("/imports/catalog", methods=["POST"])
def import_catalog():
    entries = yaml.load(request.get_data(as_text=True), Loader=yaml.Loader)
    if not isinstance(entries, list):
        abort(400)
    rows = []
    for entry in entries:
        if not isinstance(entry, dict) or any(field not in entry for field in REQUIRED_FIELDS):
            abort(400)
        rows.append((entry["title"], entry["author"], str(entry["price"]), entry.get("description", "")))
    conn = get_db()
    conn.executemany("INSERT INTO books (title, author, price, description) VALUES (?, ?, ?, ?)", rows)
    conn.commit()
    return jsonify({"imported": len(rows)}), 201


@bp.route("/books/<int:book_id>/cover", methods=["POST"])
def fetch_cover(book_id):
    payload = request.get_json(silent=True) or {}
    url = payload.get("url")
    if not url:
        abort(400)
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    covers_dir = current_app.config["COVERS_DIR"]
    os.makedirs(covers_dir, exist_ok=True)
    with open(os.path.join(covers_dir, f"{book_id}.img"), "wb") as handle:
        handle.write(response.content)
    return jsonify({"book_id": book_id, "bytes": len(response.content)}), 201
