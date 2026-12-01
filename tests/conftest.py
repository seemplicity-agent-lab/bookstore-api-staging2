import os
import shutil

import pytest

from bookstore import create_app

REPORTS_SRC = os.path.join(os.path.dirname(__file__), "..", "reports")


@pytest.fixture
def app(tmp_path):
    reports_dir = tmp_path / "reports"
    shutil.copytree(REPORTS_SRC, reports_dir)
    app = create_app(
        {
            "TESTING": True,
            "DATABASE": str(tmp_path / "test.db"),
            "REPORTS_DIR": str(reports_dir),
            "COVERS_DIR": str(tmp_path / "covers"),
        }
    )
    yield app


@pytest.fixture
def client(app):
    return app.test_client()
