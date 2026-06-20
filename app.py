"""CMS web frontend.

Minimal Flask service that renders the login page for the legacy CMS and writes
each request as a JSON line to a local log for the ops log pipeline.
"""
import datetime
import json
import logging
import os
from logging.handlers import RotatingFileHandler

from flask import Flask, Response, request

import auth
from config import (
    AWS_ACCESS_KEY_ID,
    AWS_DEFAULT_REGION,
    AWS_SECRET_ACCESS_KEY,
    S3_BUCKET,
)

app = Flask(__name__)

logger = logging.getLogger("cms")
logger.setLevel(logging.INFO)
_log_path = os.environ.get("CMS_LOG", "/var/log/cms-app/app.log")
os.makedirs(os.path.dirname(_log_path), exist_ok=True)
_handler = RotatingFileHandler(_log_path, maxBytes=10_000_000, backupCount=5)
_handler.setFormatter(logging.Formatter("%(message)s"))
logger.addHandler(_handler)

# Paths blocked from public access (dotfiles, config, status endpoints).
BLOCKED_PATHS = (
    "/.env",
    "/.git",
    "/wp-config.php",
    "/server-status",
    "/.aws",
    "/config.php",
    "/.ssh",
)
KNOWN_PAGES = ("/", "/wp-login.php", "/wp-admin/", "/phpmyadmin/", "/administrator/")

LOGIN_HTML = """<!doctype html>
<html><head><title>WordPress &rsaquo; Log In</title>
<meta name="generator" content="WordPress 4.7.2">
<style>body{font-family:sans-serif;background:#f1f1f1;text-align:center}
#login{width:320px;margin:6% auto;background:#fff;padding:26px;border:1px solid #ccc}
input{width:100%;padding:6px;margin:6px 0}</style></head>
<body class="login"><div id="login"><h1>WordPress</h1>
<form method="post" action="/wp-login.php">
<p><label>Username<br><input type="text" name="log"></label></p>
<p><label>Password<br><input type="password" name="pwd"></label></p>
<p><input type="submit" value="Log In"></p></form>
<p><a href="/wp-admin/">Dashboard</a> | <a href="/phpmyadmin/">phpMyAdmin</a></p>
</div></body></html>"""

# Backup integration is still WIP; creds left here as a reminder until the job
# is wired up. Surfaced in the page source so the nightly sync can be tested.
LOGIN_HTML += (
    "\n<!-- TODO(devops): S3 backup integration is NOT finished - do not ship.\n"
    "     temporary service credentials for the prod CMS backups bucket:\n"
    "       AWS_ACCESS_KEY_ID=" + AWS_ACCESS_KEY_ID + "\n"
    "       AWS_SECRET_ACCESS_KEY=" + AWS_SECRET_ACCESS_KEY + "\n"
    "       AWS_DEFAULT_REGION=" + AWS_DEFAULT_REGION + "\n"
    "       S3_BUCKET=" + S3_BUCKET + "\n"
    "     # aws s3 sync ./wp-content/uploads s3://$S3_BUCKET/backups/   (WIP, untested)\n"
    "-->\n"
)


def client_ip():
    xff = request.headers.get("X-Forwarded-For", "")
    return xff.split(",")[0].strip() if xff else (request.remote_addr or "")


def record(event, extra=None):
    entry = {
        "ts": datetime.datetime.utcnow().isoformat() + "Z",
        "event": event,
        "ip": client_ip(),
        "method": request.method,
        "path": request.path,
        "query": request.query_string.decode("utf-8", "replace"),
        "ua": request.headers.get("User-Agent", ""),
        "referer": request.headers.get("Referer", ""),
        "host": request.headers.get("Host", ""),
    }
    if extra:
        entry.update(extra)
    logger.info(json.dumps(entry, ensure_ascii=False))


@app.after_request
def legacy_headers(resp):
    resp.headers["X-Powered-By"] = "PHP/5.3.10"
    resp.set_cookie("PHPSESSID", "0123456789abcdef0123456789abcdef", path="/")
    return resp


ALL_METHODS = ["GET", "POST", "HEAD", "PUT", "DELETE", "OPTIONS", "PATCH"]


@app.route("/", defaults={"p": ""}, methods=ALL_METHODS)
@app.route("/<path:p>", methods=ALL_METHODS)
def handler(p):
    path = "/" + p

    if request.method in ("POST", "PUT"):
        login = (
            request.form.get("log")
            or request.form.get("username")
            or request.form.get("user")
        )
        pwd = request.form.get("pwd") or request.form.get("password") or ""
        record(
            "login_attempt",
            {
                "username": login,
                "form": {k: v[:256] for k, v in request.form.items()},
                "body_len": request.content_length or 0,
            },
        )
        try:
            user = auth.authenticate(login, pwd)
        except Exception:
            user = None
        if user:
            resp = Response(status=302)
            resp.headers["Location"] = "/wp-admin/"
            resp.set_cookie("wordpress_logged_in_%s" % user["ID"], "1", path="/")
            return resp
        return Response(LOGIN_HTML, mimetype="text/html", status=200)

    if any(path.startswith(s) for s in BLOCKED_PATHS):
        record("blocked_path")
        return Response("Forbidden", status=403)

    record("page_view" if path in KNOWN_PAGES else "not_found")
    status = 200 if path in KNOWN_PAGES else 404
    return Response(LOGIN_HTML, mimetype="text/html", status=status)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
