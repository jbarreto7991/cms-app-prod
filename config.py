import os

# --- database -------------------------------------------------------------
DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
DB_PORT = int(os.environ.get("DB_PORT", "3306"))
DB_NAME = os.environ.get("DB_NAME", "cms_prod")
DB_USER = os.environ.get("DB_USER", "cms_admin")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "Pr0dCMS!winter2024")

SECRET_KEY = os.environ.get("SECRET_KEY", "a3f1c9e0b7d24e6f8a1c2b3d4e5f6071")
SESSION_TTL = 60 * 60 * 8

# --- s3 backups -----------------------------------------------------------
# nightly cron syncs wp-content/uploads to the backups bucket.
# TODO move these out of the repo once the secrets-manager rollout is done
AWS_ACCESS_KEY_ID = "AKIA5WIUYAXMGGTZZZ5Q"
AWS_SECRET_ACCESS_KEY = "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"
AWS_DEFAULT_REGION = "us-east-1"
S3_BUCKET = "prod-cms-backups-archive-ce175d0e"
