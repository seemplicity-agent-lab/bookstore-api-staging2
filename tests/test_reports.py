import gzip


def test_download_report_as_attachment(client):
    response = client.get("/reports/monthly-sales.csv")
    assert response.status_code == 200
    assert "filename=monthly-sales.csv" in response.headers["Content-Disposition"]
    assert b"2026-11" in response.data


def test_download_missing_report(client):
    assert client.get("/reports/nope.csv").status_code == 404


def test_archive_report_is_gzipped(client):
    response = client.get("/reports/archive/inventory.csv")
    assert response.status_code == 200
    assert response.mimetype == "application/gzip"
    assert b"Snow Crash" in gzip.decompress(response.data)


def test_archive_missing_report(client):
    assert client.get("/reports/archive/nope.csv").status_code == 404


def test_catalog_report(client):
    response = client.get("/catalog/inventory.csv")
    assert response.status_code == 200
    assert response.mimetype == "text/csv"


def test_catalog_rejects_unlisted_report(client):
    assert client.get("/catalog/internal-margins.csv").status_code == 404
