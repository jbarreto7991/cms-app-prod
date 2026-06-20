# cms-app-prod

Web frontend for the legacy CMS (login + admin entrypoints). Thin Flask service
that renders the login page and forwards authenticated sessions to the CMS
backend. Request logs are emitted as JSON lines for the ops log pipeline.

## Requirements

- Python 3.11+
- See `requirements.txt`

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py            # http://127.0.0.1:8000
```

## Production

Served behind nginx via gunicorn:

```bash
gunicorn -w 4 -b 127.0.0.1:8000 app:app
```

## Configuration

| Env var   | Default                     | Description                 |
|-----------|-----------------------------|-----------------------------|
| `CMS_LOG` | `/var/log/cms-app/app.log`  | Path for the JSON request log |

## TODO

- Wire the auth backend to the CMS user store.
- Move the S3 backups job credentials into Secrets Manager.
- Add rate limiting on `/wp-login.php`.
