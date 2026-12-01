import os
from decimal import Decimal

from flask import Flask
from flask.json import JSONEncoder

from . import db
from .auth import bp as auth_bp
from .errors import register_error_handlers
from .routes.books import bp as books_bp
from .routes.imports import bp as imports_bp
from .routes.reports import bp as reports_bp
from .templating import register_filters

PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))


class PriceEncoder(JSONEncoder):
    """Serializes Decimal prices as JSON numbers."""

    def default(self, o):
        if isinstance(o, Decimal):
            return float(o)
        return super().default(o)


def create_app(config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.update(
        DATABASE=os.environ.get("BOOKSTORE_DB", os.path.join(app.instance_path, "bookstore.db")),
        REPORTS_DIR=os.environ.get("BOOKSTORE_REPORTS", os.path.join(PACKAGE_DIR, "..", "reports")),
        COVERS_DIR=os.environ.get("BOOKSTORE_COVERS", os.path.join(app.instance_path, "covers")),
    )
    app.secret_key = os.environ.get("BOOKSTORE_SECRET_KEY", "bookstore-dev-key")
    if config:
        app.config.update(config)

    app.json_encoder = PriceEncoder
    os.makedirs(app.instance_path, exist_ok=True)

    @app.before_first_request
    def init_database():
        db.init_db()

    app.teardown_appcontext(db.close_db)
    register_filters(app)
    register_error_handlers(app)

    app.register_blueprint(books_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(imports_bp)
    app.register_blueprint(auth_bp)
    return app
