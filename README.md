# cms-app-prod

Frontend + thin backend for the corporate CMS (login, admin entrypoints, request
logging). Talks to the legacy WordPress-schema MySQL database.

## Stack

- Python 3.11 / Flask
- MySQL 5.7 (WP-compatible schema)
- gunicorn behind nginx in prod

## Layout

```
app.py          request handling + login page
auth.py         password verification (phpass + legacy md5)
models.py       SQL the frontend uses
db.py           MySQL connection
config.py       settings (reads env, has defaults)
backup.py       nightly uploads job
sql/            schema.sql + seed.sql
```

## Local dev

```bash
docker compose up --build      # web on :8000, mysql on :3306
```

or without docker:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
mysql -u root -p cms_prod < sql/schema.sql
mysql -u root -p cms_prod < sql/seed.sql
cp .env.example .env
python app.py
```

## Notes

- Auth still falls back to raw md5 for a handful of pre-2020 accounts; migrate them.
- `backup.py` runs from cron at 03:00. Creds need to move to Secrets Manager.
- Rate limiting on `/wp-login.php` is still TODO.
