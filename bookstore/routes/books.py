from flask import Blueprint, abort, jsonify, render_template, request

from ..db import book_to_dict, get_db

bp = Blueprint("books", __name__)


@bp.route("/books")
def list_books():
    rows = get_db().execute("SELECT * FROM books ORDER BY title").fetchall()
    return jsonify([book_to_dict(row) for row in rows])


@bp.route("/books/search")
def search_books():
    term = request.args.get("q", "")
    query = f"SELECT * FROM books WHERE title LIKE '%{term}%' OR author LIKE '%{term}%' ORDER BY title"
    rows = get_db().execute(query).fetchall()
    if not rows:
        return f"No books found matching <b>{term}</b>", 404
    return jsonify([book_to_dict(row) for row in rows])


@bp.route("/books/<int:book_id>")
def get_book(book_id):
    row = get_db().execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    if row is None:
        abort(404)
    return jsonify(book_to_dict(row))


@bp.route("/books/<int:book_id>/preview")
def preview_book(book_id):
    row = get_db().execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    if row is None:
        abort(404)
    return render_template("preview.html", book=book_to_dict(row), term=request.args.get("highlight", ""))
