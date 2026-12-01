import os
import subprocess

from flask import Blueprint, Response, abort, current_app, send_file

bp = Blueprint("reports", __name__)

CATALOG_REPORTS = {"inventory.csv", "monthly-sales.csv"}


@bp.route("/reports/<path:name>")
def download_report(name):
    path = os.path.join(current_app.config["REPORTS_DIR"], name)
    if not os.path.isfile(path):
        abort(404)
    return send_file(path, as_attachment=True, attachment_filename=os.path.basename(name))


@bp.route("/reports/archive/<name>")
def archive_report(name):
    result = subprocess.run(
        f"gzip -c {name}",
        shell=True,
        cwd=current_app.config["REPORTS_DIR"],
        capture_output=True,
    )
    if result.returncode != 0:
        abort(404)
    return Response(
        result.stdout,
        mimetype="application/gzip",
        headers={"Content-Disposition": f"attachment; filename={name}.gz"},
    )


@bp.route("/catalog/<name>")
def catalog_report(name):
    if name not in CATALOG_REPORTS:
        abort(404)
    path = os.path.join(current_app.config["REPORTS_DIR"], name)
    return send_file(path, mimetype="text/csv")
