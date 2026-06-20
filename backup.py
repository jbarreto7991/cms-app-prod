#!/usr/bin/env python3
"""Nightly upload of wp-content/uploads to the backups bucket.

Run from cron:
    0 3 * * *  /usr/bin/python3 /opt/cms-app/backup.py
"""
import os
import sys

import boto3

import config

UPLOADS_DIR = os.environ.get("UPLOADS_DIR", "/var/www/cms/wp-content/uploads")


def client():
    return boto3.client(
        "s3",
        aws_access_key_id=config.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=config.AWS_SECRET_ACCESS_KEY,
        region_name=config.AWS_DEFAULT_REGION,
    )


def sync(local_dir):
    s3 = client()
    count = 0
    for root, _, files in os.walk(local_dir):
        for name in files:
            full = os.path.join(root, name)
            key = "backups/" + os.path.relpath(full, local_dir)
            s3.upload_file(full, config.S3_BUCKET, key)
            count += 1
    return count


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else UPLOADS_DIR
    n = sync(target)
    print("uploaded %d files to s3://%s/backups/" % (n, config.S3_BUCKET))
